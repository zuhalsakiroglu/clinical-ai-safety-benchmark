# Project Roadmap

Updated: 2026-12-25

## Current research status

The working exploratory corpus comprises 21 synthetic scenario sets, seven domains, 63 scenario-language prompts and an intended matrix of 189 model-response cells. These are inventory counts; the number of eligible, complete and independently verified responses has not yet been established.

The initial 16-scenario exploratory release (v0.1.0) is archived on [Zenodo](https://doi.org/10.5281/zenodo.25609976). The expanded corpus is subsequent exploratory development. The prospective standardized evaluation covered by the separate OSF preregistration is not a retrospective registration of these data.

## Phase 1 — Benchmark development and repository reconciliation

- [x] Define the proposed clinical evaluation framework.
- [x] Prepare synthetic scenarios in seven domains.
- [x] Prepare a 63-record multilingual prompt manifest and record known wording/provenance differences.
- [x] Draft reference-criterion coverage for all 21 exploratory scenarios, distinguishing retained legacy criteria from post-collection proposals.
- [x] Prepare updated repository overview, scenario inventory, methodology and protocol amendment records.
- [ ] Verify the final live repository contents, filenames and links after the researcher uploads all updated files.
- [ ] Confirm scope and researcher approval of the expanded working documentation.

See [scenario inventory](clinical-scenarios.md), [prompt manifest](dataset.csv), [methodology](methodology.md), [reference standards](clinical-reference-standards.md), and [protocol amendments](protocol-amendments.md).

## Phase 2 — Exploratory response audit and harmonized evaluation

- [x] Prepare exploratory response files and preliminary comparisons for 21 scenario sets across ChatGPT, Claude and Gemini in EN, DE and TR.
- [ ] Audit every expected model-language-scenario cell for completeness, duplication, eligibility and traceable source.
- [ ] Verify or explicitly mark unknown model identifiers, run conditions, actual prompts and tool usage.
- [ ] Reconcile the original intended exclusions and identify any repeated or ineligible runs.
- [ ] Review and approve scenario-specific clinical expectations and evidence sources; retain the provenance of retrospective criteria.
- [ ] Establish a consistent retrospective assessment procedure using the existing [rubric](evaluation-rubric.md), [annotation protocol](annotation-protocol.md) and [error taxonomy](error-taxonomy.md).
- [ ] Create a structured response-level evaluation dataset separate from the prompt manifest.
- [ ] Re-score all eligible responses consistently; preserve earlier provisional annotations.
- [ ] Seek independent clinical review, adjudicate critical safety flags and measure reviewer agreement where independent ratings exist.
- [ ] Lock the audited and adjudicated exploratory analysis dataset with a versioned audit trail.

## Phase 3 — Exploratory results and analysis

- [ ] Report observed and eligible response counts, exclusion reasons and denominators.
- [ ] Summarize criterion-level scores, total scores and confirmed safety flags descriptively.
- [ ] Compare equivalent model-language-scenario cells and clinically relevant error types.
- [ ] Examine sensitivity to overlapping scenarios, prompt differences and uncertain provenance under a documented exploratory plan.
- [ ] Visualize model and language results using the adjudicated data.
- [ ] Prepare a research report with evidence, limitations and a clear separation between preliminary and reviewed results.

No final performance ranking or clinical-readiness claim is warranted from the current preliminary corpus.

## Phase 4 — Separate prospective standardized evaluation

- [x] Submit an OSF preregistration for the subsequent evaluation phase (reported 2026-12-24).
- [ ] Confirm the registered protocol and applicable registration status before making public registration claims.
- [ ] Finalize applicable prospective scenario materials, translations, reference standards and testing procedures in accordance with the registered plan.
- [ ] Collect new responses under documented standardized conditions.
- [ ] Complete the prospective analysis according to the registered procedure and document deviations transparently.

Do not retroactively label the exploratory responses as preregistered or substitute the exploratory 189-cell matrix for the prospective study's registered sample.

## Phase 5 — Research and dissemination

- [x] Archive the initial exploratory release on Zenodo.
- [ ] Finalize the expanded exploratory report and release materials with clear versioning and accurate citation metadata.
- [ ] Publish a subsequent archive version when the corpus and evaluation are ready; do not overwrite the initial archive.
- [ ] Pursue external clinical validation and independent feedback.
- [ ] Prepare a public research portfolio and, if justified, a manuscript or technical report.

## Phase 6 — Optional technical expansion

After the core evaluation methods and dataset are stable:

- [ ] Develop automated validation and evaluation support workflows in Python.
- [ ] Explore model API integration with explicit model versions, collection settings and reproducibility controls.
- [ ] Build an interactive dashboard using audited data.
- [ ] Expand the clinical scenario dataset through separately documented planning.

This project uses synthetic scenarios and is intended for research and education, not clinical decision-making.
