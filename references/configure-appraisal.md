# Configure quality or risk-of-bias appraisal

**Ask.** Confirm the study designs, appraisal instrument and edition, appraisal unit, reviewer process, and how judgments affect synthesis.

**Apply.** Use the instrument maintainer's manual or original publication. Map its questions and allowed answers to quality entries in protocol.yaml. Save interpretation rules in research-setup.md or the instrument notes. Keep source anchors and rationale for each judgment. The current quality stage operates on reports and validates the supplied answers. Record any overall rating rule and apply it explicitly.

**Extend.** For study-level or outcome-level appraisal, inspect scripts/slr_workbench/models.py for entity and role constraints, service.py for judgment validation and requirements, and reporting.py and evidence_trail.py for outputs. Keep the appraisal unit visible throughout the decision and export.

**Verify.** Use at least one supported and one unclear judgment from a pilot. Check that the registered answer scale, anchors, and missingness survive export. Verify each overall rating rule against an example from the instrument.
