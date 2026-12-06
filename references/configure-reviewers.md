# Configure screening and reviewer rules

**Ask.** Confirm stage-specific eligibility criteria, reviewer assignments, independence, and how disagreements are resolved. Clarify when an unclear result should move to full-text review.

**Apply.** Set eligibility criteria by stage and reviewer identities in protocol.yaml. Its reviewer minimum is protocol-wide. Use blinded review views when independence is required. Keep recommendations hidden until the reviewer records their own answer. Show the evidence and exact decision to the researcher. Use the conversational confirmation workflow to record the decision and any adjudication.

**Extend.** For different reviewer minima or blinding rules by stage, inspect models.py, effective_decision and decide in service.py, and review_support.py under scripts/slr_workbench. Make stage overrides explicit and retain the protocol-wide default for older reviews.

**Verify.** Exercise pending, include, exclude, unclear, conflict and adjudication outcomes. Check that a draft leaves the effective decision pending. Check that the required number of human judgments is enforced and the intended blinded view hides recommendations.
