# Configure the methodology

**Ask.** Confirm the field, question, type of study, designs to include, and any method the researcher needs to follow. Ask whether an institutional or venue rule affects the choice.

**Find the method.** Prefer the publisher's current handbook, original methods paper, or maintained official manual. Compare options by fit to the question, unit of analysis, required stages, appraisal, and intended synthesis. Show the exact standard and edition when available. If you cannot verify the method, follow the [source access fallback](research-setup.md#when-you-cannot-access-a-required-source). Ask for the method guidance or the specific requirements needed to choose or configure it. Keep conduct guidance, appraisal instruments, statistical methods, and reporting guidance identifiable as separate choices.

**Apply.** In research-setup.md record the selected method, source section, adaptations, and reviewer decisions. In protocol.yaml set the question, sources, eligibility, reviewers, appraisal, extraction and synthesis. In workflow.yaml encode supported stages and gates. Map each method requirement to an enforced setting, a model or researcher task, or an outstanding implementation.

**Extend.** For new decision logic or units, inspect models.py, service.py, reporting.py and the relevant subsystem under scripts/slr_workbench. Add only the behavior the method requires and a fixture that exercises it. Keep the current default behavior for existing projects.

**Verify.** Compare the setup against the source method one requirement at a time. Show which checks ran and which require researcher review. Register and approve the exact formal review revision through the confirmation workflow.
