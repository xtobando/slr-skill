# Configure data extraction

**Ask.** Confirm which measurements and descriptors answer each research question. Identify units, acceptable values, repeated observations, comparison groups, time points, and the policy for missing values.

**Apply.** Give each field a stable ID in protocol.yaml and link it to its research question. Use built-in text, number, integer, boolean, and list types where they express the data. Use supported statuses for missing or unclear evidence. Pilot the form on full texts and give each observed value a valid source anchor. Keep units and normalization rules in field descriptions or project notes.

**Extend.** For outcome-by-time records or other repeated structures, inspect ExtractionField and ExtractedValue in scripts/slr_workbench/models.py, type and evidence checks in service.py, and exported values in reporting.py and evidence_trail.py. Give each observation its own stable identifiers and anchors. Preserve readability of previously recorded fields.

**Verify.** Exercise multiple measurements from one report, inconsistent units, an explicit missing value, and a malformed value. Confirm that the report preserves the per-observation source and expected units.
