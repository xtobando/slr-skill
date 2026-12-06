# Configure the evidence trail and exports

**Ask.** Confirm which claims need a trail, what evidence they should link to, who will receive the export, and what can be shared.

**Apply.** Give claims stable IDs using templates/claims.json. Use approved extraction fields, project files with locators, or external source links as appropriate. For a review, run report with the claims file at the intended snapshot. For a standalone paper, run manuscript-evidence. Inspect the Markdown, JSON, and manifest where present. Review local files and redact private information before external sharing. Include documents only when distribution is permitted.

**Extend.** Inspect scripts/slr_workbench/evidence_trail.py and reporting.py. For a portable export, use relative scoped paths, stable source IDs, and checksums. Clearly flag artifacts that require separate access. Maintain the same review snapshot and resolution rules for each output format.

**Verify.** Open the package from a clean directory. Check one complete link, one missing source, one claim that needs multiple items, and a prior decision snapshot when applicable. Confirm what each passage or artifact supports. Preserve claims with incomplete links.
