"""Explicit conversational confirmations for model-operated workspaces.

A confirmation records user intent as relayed by the caller. It does not
authenticate the speaker or prove independent review.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .database import canonical_json
from .models import Draft


ACTIONS = {
    "approve-protocol": (("reviewer", "reason"), ()),
    "review": (("reviewer", "proposal_id"), ("draft", "adjudicate")),
    "retrieval": (("reviewer", "report_id", "status", "reason"), ()),
    "link-study": (("reviewer", "report_id", "study_id", "label"), ()),
    "unlink-study": (("reviewer", "report_id", "study_id", "reason"), ()),
    "unblind": (("reviewer", "reason"), ("stage",)),
}


def validate_action(current, action: str, payload: dict) -> None:
    if action not in ACTIONS or not isinstance(payload, dict):
        raise ValueError("Invalid confirmation action")
    required, optional = ACTIONS[action]
    if set(required) - payload.keys() or payload.keys() - set(required + optional):
        raise ValueError("Invalid confirmation payload fields")
    if any(not isinstance(payload[key], str) or not payload[key].strip() for key in required):
        raise ValueError("Confirmation payload fields must be nonempty strings")
    current.require_reviewer(payload["reviewer"])
    if "stage" in payload:
        if not isinstance(payload["stage"], str) or not payload["stage"].strip():
            raise ValueError("stage must be a nonempty string")
        current.config.stage(payload["stage"])
    if "adjudicate" in payload and type(payload["adjudicate"]) is not bool:
        raise ValueError("adjudicate must be a boolean")
    if "draft" in payload:
        if not isinstance(payload["draft"], dict):
            raise ValueError("draft must be an object")
        Draft.model_validate(payload["draft"])


def head_hash(connection) -> str:
    row = connection.execute("SELECT event_hash FROM events ORDER BY sequence DESC LIMIT 1").fetchone()
    return row[0] if row else "0" * 64


def digest(request: dict) -> str:
    return hashlib.sha256(canonical_json(request).encode()).hexdigest()


def prepare(current, action: str, path: Path) -> dict:
    current.check_ready()
    payload = json.loads(path.read_text(encoding="utf-8"))
    validate_action(current, action, payload)
    with current.db.connect() as connection:
        request = {
            "schema_version": 1,
            "review_id": current.config.protocol.review_id,
            "protocol_revision": current.config.revision,
            "event_head_hash": head_hash(connection),
            "action": action,
            "payload": payload,
        }
    details = {}
    if action == "approve-protocol":
        details = {"protocol": current.config.protocol_yaml, "workflow": current.config.workflow_yaml}
    elif action == "review":
        original = current.proposal(payload["proposal_id"])
        if current.config.protocol.reviewers.independent and not payload.get("adjudicate"):
            if "draft" not in payload:
                raise ValueError("Independent review requires the reviewer's own decision draft")
            details = {"decision": Draft.model_validate(payload["draft"]).model_dump()}
        else:
            details = {"decision": payload.get("draft", original.model_dump())}
    return {"request": request, "request_sha256": digest(request), "details": details}


def verify_head(connection, confirmation: dict | None) -> dict:
    """Called inside the existing write transaction immediately before an action."""
    if confirmation is None:
        return {}
    if head_hash(connection) != confirmation["event_head_hash"]:
        raise ValueError("Confirmation is stale or already used. Prepare it again from current state.")
    return {"confirmation": {
        "channel": "conversation_relay",
        "request_sha256": confirmation["request_sha256"],
        "response_reference": confirmation["response_reference"],
    }}


def record(current, path: Path) -> dict:
    current.check_ready()
    receipt = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(receipt, dict) or set(receipt) != {
        "request", "request_sha256", "approved", "response_reference",
    } or receipt["approved"] is not True:
        raise ValueError("An explicit approval receipt is required")
    request = receipt["request"]
    if not isinstance(request, dict) or set(request) != {
        "schema_version", "review_id", "protocol_revision", "event_head_hash", "action", "payload",
    }:
        raise ValueError("Invalid confirmation request")
    if (
        request["schema_version"] != 1
        or request["review_id"] != current.config.protocol.review_id
        or request["protocol_revision"] != current.config.revision
        or digest(request) != receipt["request_sha256"]
    ):
        raise ValueError("Confirmation does not match this review, revision, or request")
    reference = receipt["response_reference"]
    if reference is not None and (not isinstance(reference, str) or not reference.strip()):
        raise ValueError("Use a nonempty response reference or null")
    action, payload = request["action"], request["payload"]
    validate_action(current, action, payload)
    confirmation = {
        "event_head_hash": request["event_head_hash"],
        "request_sha256": receipt["request_sha256"],
        "response_reference": reference,
    }
    reviewer = payload["reviewer"]
    if action == "approve-protocol":
        current.approve_protocol(reviewer, payload["reason"], confirmation=confirmation)
    elif action == "review":
        adjudicate = payload.get("adjudicate", False)
        if current.config.protocol.reviewers.independent and not adjudicate and "draft" not in payload:
            raise ValueError("Independent review requires the reviewer's own decision draft")
        revised = Draft.model_validate(payload["draft"]) if "draft" in payload else None
        return {"status": "recorded", "decision_id": current.decide(
            payload["proposal_id"], reviewer, revised, adjudicate, confirmation=confirmation
        )}
    elif action == "retrieval":
        current.retrieval_status(payload["report_id"], payload["status"], payload["reason"], reviewer,
                                 confirmation=confirmation)
    elif action == "link-study":
        current.link_study(payload["report_id"], payload["study_id"], payload["label"], reviewer,
                           confirmation=confirmation)
    elif action == "unlink-study":
        current.unlink_study(payload["report_id"], payload["study_id"], payload["reason"], reviewer,
                             confirmation=confirmation)
    elif action == "unblind":
        from .database import Database
        from .review_support import inspect_queue

        stage = payload.get("stage")
        with current.db.connect(write=True) as connection:
            metadata = verify_head(connection, confirmation)
            Database.event(
                connection, current.config.revision, "review_unblinded", "review",
                current.config.protocol.review_id,
                {"stage": stage, "reason": payload["reason"], **metadata}, "human", reviewer,
            )
        return inspect_queue(current, reviewer=reviewer, stage=stage, unblind=True)
    return {"status": "recorded", "action": action}
