# Configure ranking and prioritization

**Ask.** Check whether ranking helps at the corpus size. Confirm the ranking question, text available, and how the researcher wants sparse records handled. Propose a model or backend only when the choice matters.

**Apply.** Use rank-papers with the chosen query and supported FastEmbed or Ollama backend. Record model identity, input collection, query, and text coverage. The current command scores title and abstract together and retains records with missing abstracts as unscored. Keep all records available in screening.

**Extend.** For title-only, lexical, or hybrid scoring, add an explicit input or backend choice in scripts/slr_workbench/ranking.py and cli/parser.py. Preserve the current default and report the scoring mode in the output. When comparing scores, use the same input representation or report each analysis separately.

**Verify.** Test scored, unscored, repeated, and tied records. Check reproducible score inputs and provenance. If labels are available, assess reading priority with a defined metric and report the effect of missing text. Use eligibility decisions from screening.
