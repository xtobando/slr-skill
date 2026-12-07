# Set up a research project

Use this intake for a new project or when the researcher asks to change its methods. For a focused task such as finding one paper, use the relevant component guide directly. For an existing project, read its setup notes and configuration first. Inspect workflow, status, and pending review for a formal review. Carry forward answers the researcher already gave.

## Interview

Ask up to three relevant questions at a time. Start with the missing decisions from this group.

1. What are you producing? Offer review article, empirical study, tool paper, methods paper, or replication. Include an open choice for other work. If the researcher is unsure, ask what contribution they want to make and what evidence they have.
2. What field, topic, and research question should the work address? Ask for a provisional question or purpose if the researcher is still exploring.
3. Is there a target venue or venue goal? Record a goal such as a Q1 or Q2 journal with the ranking system and year when relevant. Ask about preferred language or deliverables only if they affect the immediate work.

Branch using the answers.

- **Review or evidence synthesis.** Ask which review type applies. Then ask about the method, protocols or required standards, accessible literature sources, and reporting requirements. Ask about eligibility, reviewers, appraisal, extraction and synthesis when those decisions become relevant.
- **Empirical, tool, methods, or replication paper.** Ask about the contribution, available evidence, study design, and how the researcher will test or substantiate the claims. Set up evidence-linked writing. Add a formal review only when it is part of the study design.
- **Method undecided.** Use the methodology guide. Offer two or three documented options and explain how each fits the question and intended output. Ask the researcher to choose the method before applying it.

## Verify sources and apply choices

Use original methods publications, maintaining organizations' manuals, official provider documentation, and current venue instructions. Record the exact title, version or edition, link, and relevant section. Check that each recommendation applies to the field, review type, and study designs at hand.

### When you cannot access a required source

1. Check the project files and materials the researcher already supplied. If web search is unavailable, a source is inaccessible, or the available material omits a requirement, identify the exact information still needed and the decision it affects.
2. Ask the researcher for that information. Request an accessible copy, the relevant excerpt, or their explicit project requirement. For a methodology, ask for the handbook or methods paper, its edition if known, and the sections that govern the missing steps. If you cannot open links, ask for an upload or pasted text. Never ask for passwords or API keys in chat.
3. Record the source and section of any material the researcher supplies. If they provide a project decision without a source, record it as researcher-supplied guidance and leave external compliance unverified. Keep unresolved requirements pending in the project notes. Continue independent work and wait for the missing information before applying dependent settings or claiming compliance with an external requirement.

For a new manuscript, keep a human-readable research-setup.md in its workspace. Record the paper type, field, question, venue, review type when applicable, chosen method and version, reporting standard, evidence sources, and decisions still open. This file is a project note read by the model. Apply executable review settings in protocol.yaml, workflow.yaml, the supported auxiliary files, or the relevant command options.

Summarize the proposed choices and the effect of consequential scientific changes. Obtain explicit human approval for formal protocol revisions and scientific decisions through the decision confirmation guide. Run the commands for the researcher. Show advanced options such as embedding backends and OCR only when relevant. Preserve older revisions and identify decisions or outputs affected by an amendment.

Use the component guide's configuration path first. For a code extension, identify the missing behavior, its source requirement, the smallest affected files, and its test fixture. Make the change in the authorized checkout or a scoped branch. Preserve existing defaults, recorded reviews, and evidence identifiers. Verify the new behavior and the existing workflow. A configuration note or a document template supplies guidance. Report runtime support only for settings that the commands actually read and apply.

## Component guides

Paths under scripts/slr_workbench refer to the skill source. Paths such as protocol.yaml apply to the research workspace unless the guide names a bundled template. Expand {SLR} using [runtime setup](setup.md).

| Component | Guide |
|---|---|
| 1. Review type | [Review type](configure-review-type.md) |
| 2. Paper type | [Paper type](configure-paper-type.md) |
| 3. Methodology | [Methodology](configure-methodology.md) |
| 4. Literature providers | [Literature providers](configure-providers.md) |
| 5. Research question and scope | [Question and scope](configure-scope.md) |
| 6. Protocol and workflow | [Protocol and workflow](configure-workflow.md) |
| 7. Search strategy | [Search strategy](configure-search.md) |
| 8. Record linkage and deduplication | [Record linkage](configure-linkage.md) |
| 9. Screening and reviewer rules | [Screening and reviewers](configure-reviewers.md) |
| 10. Ranking and prioritization | [Ranking](configure-ranking.md) |
| 11. Full-text handling | [Full text](configure-full-text.md) |
| 12. Quality or risk-of-bias appraisal | [Appraisal](configure-appraisal.md) |
| 13. Data extraction | [Extraction](configure-extraction.md) |
| 14. Synthesis and analysis | [Synthesis](configure-synthesis.md) |
| 15. Reporting | [Reporting](configure-reporting.md) |
| 16. Evidence trail and export | [Evidence and export](configure-evidence.md) |

Finish with the applied choices, changed files, checks run, remaining decisions, and any unsupported features. Keep the researcher's next action in the conversation.
