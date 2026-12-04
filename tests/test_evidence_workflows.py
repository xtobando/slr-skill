"""Exercise the model-operated CLI against synthetic review and tool-paper data."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import pymupdf


CLI = Path(__file__).resolve().parents[1] / "scripts" / "slr.py"


class EvidenceWorkflows(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "project"
        self.root.mkdir()

    def cli(self, *args, error=None):
        result = subprocess.run(
            [sys.executable, str(CLI), "--project", str(self.root), *map(str, args)],
            text=True, capture_output=True, check=False,
        )
        if error is not None:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
            return None
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def write(self, name, data):
        path = self.root / name
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def confirm(self, action, **payload):
        proposal = self.cli("prepare-confirmation", action, self.write("payload.json", {
            "reviewer": "test-reader", **payload,
        }))
        receipt = self.write("receipt.json", {
            "request": proposal["request"], "request_sha256": proposal["request_sha256"],
            "approved": True, "response_reference": "synthetic-cli-fixture",
        })
        return self.cli("record-confirmation", receipt)

    def stage(self, revision, stage, entity_type, entity_id, suggestion, evidence, values=None):
        path = self.write("proposal.json", {
            "protocol_revision": revision,
            "entity_type": entity_type,
            "entity_id": entity_id,
            "stage": stage,
            "suggestion": suggestion,
            "rationale": "Synthetic fixture satisfies the declared screening criterion.",
            "criteria": ["IC1"] if "text" in stage or stage == "full_text" else [],
            "evidence": evidence,
            "values": values or {},
        })
        proposal = self.cli("submit", path)["proposal_id"]
        return self.confirm("review", proposal_id=proposal)["decision_id"]

    def test_review_trace_records_snapshot_and_does_not_reuse_approval(self):
        self.root.rmdir()
        self.cli("new-review", "--reviewer", "test-reader")
        revision = self.cli("init")["protocol_revision"]
        self.confirm("approve-protocol", reason="Test fixture approval")
        self.cli("record-confirmation", self.root / "receipt.json", error="stale or already used")
        tampered = json.loads((self.root / "receipt.json").read_text())
        tampered["request"]["payload"]["reason"] = "Changed after confirmation"
        self.cli("record-confirmation", self.write("tampered.json", tampered), error="does not match")
        disclosed = self.confirm("unblind", reason="Test fixture disclosure", stage="title_abstract")
        self.assertFalse(disclosed["blind"])

        self.cli(
            "import-records", self.write("records.json", [
                {"source_record_id": "source-a", "title": "Empirical LLM testing",
                 "abstract": "We evaluate a large language model for software testing."},
            ]),
            "--run-id", "search-a", "--source", "demo-database",
            "--query", "LLM testing", "--searched-at", "2026-01-01T00:00:00+00:00",
        )
        record = self.cli("records")[0]
        report_id = record["report_id"]
        self.stage(revision, "title_abstract", "record", record["id"], "include", [
            {"source": "abstract", "quote": "We evaluate a large language model for software testing."}
        ])
        pdf = self.root / "original.pdf"
        # A text-only fixture keeps the citation content and PDF identity synchronized.
        quote = "The experiment evaluates two systems."
        with pymupdf.open() as doc:
            doc.new_page().insert_text((40, 50), quote)
            doc.save(pdf)
        self.cli("attach", report_id, pdf, "--kind", "pdf")
        text = self.root / "source.md"
        text.write_text("<!-- page: 1 -->\n" + quote, encoding="utf-8")
        document_id = self.cli("attach", report_id, text)["document_id"]
        anchor = {"source": "document", "quote": quote, "document_id": document_id, "page": 1}
        self.stage(revision, "full_text", "report", report_id, "include", [anchor])
        self.stage(revision, "quality", "report", report_id, "approved", [anchor], {
            "Q1": {"status": "observed", "value": "yes", "evidence": [anchor]},
            "Q2": {"status": "not_reported"},
        })
        values = {"methodology": {"status": "observed", "value": "Two systems", "evidence": [anchor]},
                  "algorithms": {"status": "not_reported"}, "metrics": {"status": "not_reported"},
                  "limitations": {"status": "not_reported"}}
        extraction = self.stage(revision, "extraction", "report", report_id, "approved", [], values)
        claims = self.write("claims.json", {"schema_version": 1, "claims": [
            {"id": "C1", "text": quote, "evidence": [
                {"kind": "extraction", "decision_id": extraction, "field_id": "methodology"},
                {"kind": "artifact", "path": "source.md", "locator": "page 1"},
            ]},
            {"id": "C2", "text": "Uncited claim.", "evidence": []},
            {"id": "C3", "text": "Observation unavailable.", "evidence": [
                {"kind": "extraction", "decision_id": extraction, "field_id": "metrics"},
            ]},
        ]})
        export = Path(self.cli("report", "--claims", claims)["export_directory"])
        trail_path = export / "evidence_trail.json"
        trail = json.loads(trail_path.read_text())
        self.assertEqual([c["status"] for c in trail["claims"]], ["linked", "unlinked", "incomplete"])
        resolved = trail["claims"][0]["evidence"][0]
        self.assertEqual(resolved["passages"][0]["page"], 1)
        self.assertEqual(resolved["origins"][0]["search"]["id"], "search-a")
        self.assertIn("declared screening criterion", resolved["full_text_screening"]["rationale"])
        manifest = json.loads((export / "manifest.json").read_text())
        self.assertEqual(manifest["files"][trail_path.name], hashlib.sha256(trail_path.read_bytes()).hexdigest())
        self.stage(revision, "extraction", "report", report_id, "revise", [], values)
        latest = Path(self.cli("report", "--claims", claims)["export_directory"])
        self.assertEqual(json.loads((latest / trail_path.name).read_text())["claims"][0]["status"], "incomplete")
        old = Path(self.cli("report", "--claims", claims, "--at-sequence", trail["event_sequence"])["export_directory"])
        self.assertEqual(json.loads((old / trail_path.name).read_text()), trail)
        legacy = Path(self.cli("report")["export_directory"])
        self.assertFalse((legacy / trail_path.name).exists())
        self.assertEqual(self.cli("audit")["sqlite_integrity"], "ok")

    def test_tool_paper_can_use_project_artifacts_without_review_database(self):
        self.write("verification.json", {"status": "passed"})
        claims = self.write("claims.json", {"schema_version": 1, "claims": [
            {"id": "run-1", "text": "The verification passed.", "evidence": [
                {"kind": "artifact", "path": "verification.json", "locator": "status"},
            ]},
            {"id": "run-2", "text": "The run was replicated.", "evidence": [
                {"kind": "artifact", "path": "../unavailable.json", "locator": "summary"},
            ]},
        ]})
        output = Path(self.cli("manuscript-evidence", claims, "--output", self.root / "out")["export_directory"])
        trail = json.loads((output / "evidence_trail.json").read_text())
        self.assertEqual([c["status"] for c in trail["claims"]], ["linked", "incomplete"])
        self.assertIn("../verification.json", (output / "evidence_trail.md").read_text())


if __name__ == "__main__":
    unittest.main()
