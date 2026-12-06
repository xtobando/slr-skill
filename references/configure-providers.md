# Configure literature providers

**Ask.** Identify the database, coverage need, and authorized access route. Confirm metadata search and full-text rights independently. Use official API and export documentation for query syntax, authentication, pagination, rate limits, and permitted retention.

**Apply.** Run {SLR} search-providers. Use a listed adapter when possible. For IEEE Xplore, check credential status using the ieee provider ID. Guide the researcher through official private credential setup when needed. Keep secrets outside the review, chat, and source code. Dry-run the query, then run a small live check only with the required authorization. For manual exports, use the provider's authorized export flow. Record query, filters, search date, source, and whether the export was limited. Register the source in protocol.yaml and use the supported import operation after protocol approval.

**Extend.** Add the provider in scripts/slr_workbench/search/catalog.py and implement request construction, page parsing, and record normalization in search/adapters.py. Reuse search/service.py, search/http.py, search/archive.py and search/credentials.py. Inspect CLI credential choices if the documented authentication fields differ. Use official endpoints and preserve stable source IDs, raw archive receipts where permitted, and credential redaction.

**Verify.** Test the first and last page, empty results, missing abstract, repeated page, authorization failure, and rate-limit behavior. Verify import from the archived manifest. Report the outcome for a known relevant record and any content-retention limits.
