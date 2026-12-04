# Draft and revise research papers

1. Identify the paper type, intended audience, venue, language, source material, and requested deliverables. Use the venue's current instructions when the user gives a venue. Use the supplied structure and terminology where applicable.
2. Outline the contribution and collect evidence appropriate to each assertion. Use protocol decisions and evidence extracts for systematic reviews. Use experiment outputs and run logs for empirical papers. Use versioned implementations and verification results for tool papers. Use assumptions and supporting sources for conceptual papers. Use original and reproduction artifacts for replication papers.
3. Freeze claim IDs and track what each item supports. Record provenance and limitations. Mark planned work, missing data, uncertainty, and failed checks. Ask the researcher to resolve consequential scientific decisions in the conversation. Use the researcher's stated choices and describe who made them.
4. Draft the paper from checked evidence. Adapt the argument and sections to the paper type. For a revision, preserve the author's wording and the requested scope. Verify citations against original sources, regenerate reported counts, and inspect the compiled deliverable when applicable.
5. Use the commands as model-operated tools. Keep claims and exports in the user's workspace. Use the format in [the claim template](../templates/claims.json). Use one stable ID per checkable assertion. Leave the evidence array empty when no source link is available so the assertion stays visible.
6. For a completed review, use the effective extraction decision ID from the report summary and the protocol field ID for each extraction reference. Run the report command with the claims file at the intended snapshot. For other papers, run the manuscript-evidence command with the project, claims file, and a new output directory. Use paths relative to the project for local evidence, and give each reference a page, section, figure, result key, or similar locator.
7. Open the Markdown and JSON evidence trail. Follow the links and verify the scope of each claim. A linked artifact or stated locator records provenance. Its relevance and scientific support require inspection. Check workspace links and remove confidential material before sharing an export externally.

## Model-operated export commands

```
{SLR} --project REVIEW_WORKSPACE report --claims CLAIMS_JSON
{SLR} --project MANUSCRIPT_WORKSPACE manuscript-evidence CLAIMS_JSON --output NEW_DIRECTORY
```
