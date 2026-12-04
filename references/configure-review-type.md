# Configure the review type

**Ask.** What should the review produce? Clarify whether the user wants an answer to a focused question, a map of the literature, a description of a field, or a synthesis of prior reviews. Ask about time constraints and available reviewers. Offer a documented review type when the researcher is unsure.

**Apply.** Check the original methods guidance for the chosen type. Record the choice and required stages in research-setup.md. Use the workspace protocol.yaml for criteria, questions, sources and outputs. Use workflow.yaml for the stage order and prerequisites. Keep the current screening, appraisal and extraction roles consistent with the schema.

**Extend.** If the method omits a core role, changes its unit, or requires new stage semantics, inspect roles and validation in scripts/slr_workbench/models.py, prerequisites in service.py, and projections in reporting.py. Test the role change through submission, decisions, and the report. Review type alone cannot change those behaviors.

**Verify.** Map each required step and output to a configured operation. Mark manual or unsupported steps explicitly. Dry-run a small fixture and check that required decisions occur at the expected stages.
