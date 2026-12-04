# Configure the question and scope

**Ask.** Clarify what decision the research should inform, the relevant population or setting, what is being studied, the outcomes, and the eligible study designs. Check time and language limits when they affect the scientific question.

**Apply.** Verify the question framework from the selected methods guidance. Use the framework as a drafting aid and record the resulting scope in research-setup.md. For a formal review, give each research question a stable ID in protocol.yaml and link the extraction fields to it. For a standalone study or manuscript, record the question in research-setup.md and link it to the planned study evidence. Map vague terms to observable eligibility criteria. Keep scientific eligibility criteria explicit even when a provider filter applies.

**Extend.** If another command needs structured framework fields, inspect Protocol and Question in scripts/slr_workbench/models.py and config.py. Add a backwards-compatible field only for consumers that need it. Test old and new configurations.

**Verify.** Test the wording on one clear inclusion, one exclusion, and one borderline case. Show where the question, eligibility, or extraction form needs refinement. Preserve changed criteria as a formal revision.
