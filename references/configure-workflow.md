# Configure the protocol and workflow

**Ask.** Identify the required stages, their dependencies, the decision owner, and how the project will handle changes after screening begins.

**Apply.** Start a formal workspace with new-review when needed. Edit its protocol.yaml and workflow.yaml. Use stable stage IDs and reference IDs consistently. Use the roles map for the semantic screening, appraisal and extraction stages. Check that prerequisites refer to active stages and that the stage graph has no cycles. Use init to register the exact revision. Inspect workflow, status and pending-review. Use decision confirmation to record approval.

**Extend.** Inspect scripts/slr_workbench/models.py and config.py for stage contracts. Inspect service.py for dependency and evidence validation, review_support.py for review views, and reporting.py for counts. Add a tested resolver or projection when a new stage changes the underlying decision semantics.

**Verify.** Run a small fixture that attempts a step too early, satisfies the prerequisite, and then records the decision. For a revision, identify which historical decisions require reassessment and preserve the prior snapshot.
