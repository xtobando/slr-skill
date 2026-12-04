# Configure record linkage and deduplication

**Ask.** Establish what counts as one search record, one report, and one underlying study. Ask how to handle conference and journal versions, preprints, duplicate reports, and uncertain matches.

**Apply.** Use deduplicate for exact DOI matching. Use duplicate-candidates for uncertain matches. Tune its title threshold or comparison budget when needed. For study links, show the reviewer the relevant identifiers and bibliographic evidence. Record their explicit decision through the confirmation workflow.

**Extend.** Inspect identifier normalization and deduplication in scripts/slr_workbench/service.py and candidate signals in duplicate_candidates.py. Add new match rules as explicit modes with conservative defaults. Preserve source IDs and the alternate candidates. Recheck reporting and evidence-trail links when a rule changes the canonical record.

**Verify.** Test the same DOI in two databases, different DOIs with similar titles, a missing DOI, and two distinct reports of one study. Report ambiguous links and confirm that record, report, and study totals reconcile.
