# Configure the search strategy

**Ask.** Confirm search concepts, date and language coverage, grey literature, citation searching, known relevant records, and provider limits. Ask which limitations the researcher accepts when a full search is unavailable.

**Apply.** Use official provider instructions to translate each query. Save the approved strings in protocol.yaml under sources and record planned limits. Run search-literature with a dry-run option and inspect the request parameters. Compare the executed query and filters with the approved plan. Record changes and new run IDs. Preserve continuation state for resumed searches. Use search-coverage with confirmed seed records where available.

**Extend.** Use search/service.py under scripts/slr_workbench for run semantics and coverage.py for coverage checks. Use search/citations.py for citation expansion. Add tests for truncation, resume, and filter translation before adding a new search behavior.

**Verify.** Check the query, timestamps, caps, stop reason and missing metadata for each run. Make mismatches and failed calls explicit. Interpret known-record checks as diagnostics of the tested query.
