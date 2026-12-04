"""Resolve manuscript evidence at a review snapshot or from project artifacts."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from urllib.parse import quote, urlparse

from .database import canonical_json


def read_claims(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or set(data) != {"schema_version", "claims"} or data["schema_version"] != 1:
        raise ValueError("Use a version 1 claims document")
    claims = data["claims"]
    if not isinstance(claims, list):
        raise ValueError("claims must be a list")
    seen = set()
    for claim in claims:
        if not isinstance(claim, dict) or set(claim) != {"id", "text", "evidence"}:
            raise ValueError("Each claim requires id, text and evidence")
        if any(not isinstance(claim[k], str) or not claim[k].strip() for k in ("id", "text")):
            raise ValueError("Claim IDs and text must be nonempty strings")
        if claim["id"] in seen or not isinstance(claim["evidence"], list):
            raise ValueError("Claim IDs must be unique and evidence must be a list")
        seen.add(claim["id"])
        for ref in claim["evidence"]:
            kind = ref.get("kind") if isinstance(ref, dict) else None
            fields = {
                "extraction": ("decision_id", "field_id"),
                "artifact": ("path", "locator"),
                "source": ("url", "locator"),
            }.get(kind)
            if (not fields or set(ref) != {"kind", *fields}
                    or any(not isinstance(ref[k], str) or not ref[k].strip() for k in fields)):
                raise ValueError("Invalid claim evidence reference")
            if kind == "source":
                url = urlparse(ref["url"])
                if url.scheme not in ("https", "http") or not url.hostname or url.username:
                    raise ValueError("Source URLs must be public-style HTTP or HTTPS links")
    return claims


def project_file(root: Path, path: str) -> Path | None:
    candidate = Path(path)
    if candidate.is_absolute():
        return None
    candidate = (root / candidate).resolve()
    return candidate if candidate.is_relative_to(root.resolve()) and candidate.is_file() else None


def resolve_reference(root: Path, ref: dict) -> dict:
    if ref["kind"] == "artifact":
        source = project_file(root, ref["path"])
        if source:
            with source.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            return {**ref, "status": "linked", "sha256": digest}
        return {**ref, "status": "incomplete", "issues": ["artifact_unavailable"]}
    if ref["kind"] == "source":
        return {**ref, "status": "external_reference"}
    return {**ref, "status": "incomplete", "issues": ["review_snapshot_required"]}


def decision_details(decision: dict | None) -> dict | None:
    if decision is None:
        return None
    return {
        "decision_id": decision["id"],
        "choice": decision["choice"],
        "rationale": decision["rationale"],
        "criteria": json.loads(decision["criteria_json"]),
    }


def review_trail(service, connection, cutoff, claims, summary, records, searches, duplicates):
    """Resolve against the same read transaction as the report counts."""
    approved = {
        row["extraction_decision_id"] for row in summary if row["extraction_decision_id"]
    }
    doc_ids = {
        json.loads(row["payload"])["document_id"]
        for row in service.events(connection, "document_attached", cutoff)
    }
    roles = service.config.workflow.roles
    root = service.config.root

    def resolve(ref):
        if ref["kind"] != "extraction":
            return resolve_reference(root, ref)
        decision_id = ref["decision_id"]
        if decision_id not in approved:
            return {**ref, "status": "incomplete", "issues": ["extraction_not_effective_at_snapshot"]}
        decision = connection.execute("SELECT * FROM decisions WHERE id=?", (decision_id,)).fetchone()
        report_id = decision["entity_id"]
        value = json.loads(decision["values_json"]).get(ref["field_id"])
        issues = []
        anchors = []
        if not value or value["status"] != "observed":
            issues.append("field_not_observed")
        else:
            for anchor in value["evidence"]:
                doc_id = anchor.get("document_id")
                doc = connection.execute("SELECT * FROM documents WHERE id=?", (doc_id,)).fetchone()
                document = None
                if doc and doc_id in doc_ids and doc["report_id"] == report_id:
                    document = document_record(root, doc)
                if not document or document["state"] != "available" or not anchor.get("page"):
                    issues.append("page_evidence_unavailable")
                anchors.append({**anchor, "document": document})
            if not anchors:
                issues.append("page_evidence_unavailable")
        pdfs = [
            document_record(root, row)
            for row in connection.execute(
                "SELECT * FROM documents WHERE report_id=? AND kind='pdf' ORDER BY id", (report_id,)
            )
            if row["id"] in doc_ids
        ]
        if not any(pdf["state"] == "available" for pdf in pdfs):
            issues.append("original_pdf_unavailable")
        elif len(pdfs) > 1:
            issues.append("multiple_original_pdfs")
        full_text = decision_details(service.effective_decision(
            connection, "report", report_id, roles.report_screening, cutoff
        ))
        if not full_text or full_text["choice"] != "include" or not full_text["rationale"].strip():
            issues.append("full_text_inclusion_reason_unavailable")
        origins = []
        for record in records:
            if record["report_id"] != report_id:
                continue
            run = searches[record["search_run_id"]]
            screening = None if record["id"] in duplicates else decision_details(
                service.effective_decision(connection, "record", record["id"], roles.record_screening, cutoff)
            )
            origins.append({
                "record_id": record["id"],
                "source_record_id": record["source_record_id"],
                "title": record["title"],
                "source_metadata": json.loads(record["raw_metadata"]),
                "duplicate_of": duplicates.get(record["id"]),
                "screening": screening,
                "search": {k: run[k] for k in (
                    "id", "source_id", "query", "searched_at", "import_sha256", "truncated"
                )},
            })
        if not any(
            origin["screening"] and origin["screening"]["choice"] == "include"
            and origin["screening"]["rationale"].strip() for origin in origins
        ):
            issues.append("search_or_title_abstract_inclusion_reason_unavailable")
        return {
            **ref, "report_id": report_id, "status": "incomplete" if issues else "linked",
            "issues": sorted(set(issues)),
            "value": {k: value[k] for k in ("status", "value")} if value else None,
            "passages": anchors, "original_pdfs": pdfs, "full_text_screening": full_text,
            "origins": origins,
        }

    return assemble(claims, resolve)


def document_record(root: Path, row) -> dict:
    path = project_file(root, row["local_path"])
    state = "unavailable"
    if path:
        with path.open("rb") as stream:
            state = "available" if hashlib.file_digest(stream, "sha256").hexdigest() == row["sha256"] else "checksum_mismatch"
    return {"id": row["id"], "path": row["local_path"], "sha256": row["sha256"], "state": state}


def assemble(claims, resolve):
    entries = []
    for claim in claims:
        refs = [resolve(ref) for ref in claim["evidence"]]
        status = "unlinked" if not refs else "incomplete" if any(
            ref["status"] == "incomplete" for ref in refs
        ) else "external_reference" if any(
            ref["status"] == "external_reference" for ref in refs
        ) else "linked"
        entries.append({**claim, "evidence": refs, "status": status})
    return entries


def write_trail(directory: Path, root: Path, trail: dict) -> None:
    def inline(value):
        return (str(value).replace("\n", " ").replace("\r", " ")
                .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                .replace("[", r"\[").replace("]", r"\]").replace("!", r"\!")
                .replace("*", r"\*").replace("_", r"\_").replace(chr(96), "\\" + chr(96)))

    def link(path):
        source = project_file(root, path)
        if not source:
            return inline(path)
        try:
            relative = os.path.relpath(source, directory.resolve()).replace(os.sep, "/")
        except ValueError:  # Windows volumes can differ.
            return inline(path)
        return f"[{inline(path)}]({quote(relative, safe='/')})"

    def decision_line(decision):
        if decision is None:
            return "Pending or unavailable"
        criteria = ", ".join(decision["criteria"]) or "No criterion recorded"
        return inline(f"{decision['choice']} ({decision['decision_id']}, {criteria}). {decision['rationale']}")

    lines = [
        "# Evidence trail", "",
        "Link status describes the recorded artifacts. Inspect the cited evidence to judge claim support.",
        "File links refer to the source workspace. Keep the workspace with the report for local access.",
    ]
    for claim in trail["claims"]:
        lines.extend(["", f"## {inline(claim['id'])}", "", inline(claim["text"]), "",
                      f"Link status **{claim['status']}**.", ""])
        for ref in claim["evidence"]:
            lines.append(f"- **{ref['kind']}** ({ref['status']})")
            if ref.get("issues"):
                lines.append("  - Gaps. " + ", ".join(ref["issues"]))
            if ref["kind"] == "artifact":
                lines.append(f"  - {link(ref['path'])} · {inline(ref['locator'])}")
            elif ref["kind"] == "source":
                lines.append(f"  - <{quote(ref['url'], safe=':/?&=%#@+;,[]')}> · {inline(ref['locator'])}")
            elif "passages" in ref:
                lines.append(
                    f"  - Extraction {inline(ref['decision_id'])}, field {inline(ref['field_id'])}. "
                    + inline(canonical_json(ref["value"]))
                )
                for passage in ref["passages"]:
                    doc = passage["document"]
                    pointer = link(doc["path"]) if doc and doc["state"] == "available" else "Document unavailable"
                    lines.append(f"  - {pointer}, physical page {passage['page'] or 'unknown'}. “{inline(passage['quote'])}”")
                for pdf in ref["original_pdfs"]:
                    lines.append(f"  - Original PDF. {link(pdf['path'])} ({pdf['state']})")
                lines.append("  - Full-text screening. " + decision_line(ref["full_text_screening"]))
                for origin in ref["origins"]:
                    run = origin["search"]
                    lines.append(
                        f"  - Record {inline(origin['record_id'])} ({inline(origin['source_record_id'])}). "
                        + decision_line(origin["screening"])
                    )
                    lines.append(
                        f"    - Search {inline(run['id'])}, {inline(run['source_id'])}, "
                        f"{inline(run['searched_at'])}. Query: {inline(run['query'])}"
                    )
    (directory / "evidence_trail.json").write_text(json.dumps(trail, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (directory / "evidence_trail.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def export_manuscript(root: Path, claims_path: Path, directory: Path) -> dict:
    claims = read_claims(claims_path)
    trail = {"schema_version": 1, "claims": assemble(claims, lambda ref: resolve_reference(root, ref))}
    directory.mkdir(parents=True, exist_ok=False)
    write_trail(directory, root, trail)
    return {"export_directory": directory}
