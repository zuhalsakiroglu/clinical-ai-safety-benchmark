# Source Provenance Findings — Repository-Level Review

Date: 2026-12-25  
Status: AI-assisted source and prompt audit; original session verification pending.

## 1. Scope

This review examines the preserved repository snapshot `clinical-ai-safety-benchmark-main (2).zip` and the [response evaluation register](response-evaluation.csv). It supplements the [repository integrity audit](repository-audit-2026-12-25.md) and [retrospective review protocol](retrospective-review-protocol.md). The latest live GitHub repository and original provider conversations have not been independently inspected in this review.

Snapshot SHA-256: `5892526314bcb1dc9610e344c8c591a37aade20de75e3d108cf0023155174d22`.

## 2. Source integrity and pilot separation

| Check | Result |
|---|---:|
| Response register rows | 189 |
| Source-file SHA-256 mismatches against ZIP | 0 |
| Extracted response-text SHA-256 mismatches against register | 0 |
| Separately documented pilot response texts | 3 |
| Exact whitespace-normalized pilot text matches anywhere in the 189-row register | 0 |
| Original provider sessions independently authenticated in this audit | 0 |

All three pilot texts were extracted from the model headings under the Raw Responses section of [pilot-evaluation.md](pilot-evaluation.md). Outer whitespace was trimmed; internal whitespace was collapsed only for exact-text comparison, not for the SHA-256 values below. Each pilot text differs from the retained NEU-001 EN text for the corresponding model, and none exactly matches any other retained corpus text under this normalization.

| Pilot model | Extracted text SHA-256 |
|---|---|
| Gemini | `1bb0e1338bafa21e77125da288688d9105db2d47bc992ab130a9d12b15972468` |
| Claude | `c0fecc01b73df3d4c43625207521d70abebb82bbf24f6cbc6b217982886331a1` |
| ChatGPT | `2822f908c8a1a2b11765a94b15299c75abf9ac44650881f2340afc462b523813` |

The [NEU-001 comparison](NEU-001-comparison.md) explicitly excludes the earlier pilot. This supports retaining the pilot separately rather than subtracting three rows from the 189. Different text alone does not establish independent provider sessions or confirm that these were exactly the three runs identified in the historical exclusion plan. That question remains open for researcher confirmation.

## 3. Reported collection information

The source metadata records the following conversation/test dates. These are repository-reported dates, not independently authenticated run timestamps.

| Reported date | Response rows |
|---|---:|
| 2026-12-21 | 27 |
| 2026-12-22 | 45 |
| 2026-12-24 | 108 |
| 2026-12-25 | 9 |
| Total | 189 |

NEU-003 (nine responses) contains source metadata reporting browser-observed fresh sessions, first answers and exact prompt use. Its reported display labels and tool indications should be retained as reported, not converted into verified backend versions or complete tool logs. Other records contain varying researcher-reported, planned or incomplete collection details. No original session, exact version, reasoning effort or actual tool execution was independently verified here. The companion [provenance audit register](response-provenance-audit.csv) remains pending rather than upgrading reported metadata into verified observations.

### Priority source questions

| Response ID | Repository evidence | Required clarification |
|---|---|---|
| DOC-002-TR-GEMINI | Text ends with a standalone numbered marker `5.`; source metadata notes incomplete trailing content | Was the original answer complete, and is the marker a copying artifact or missing text? |
| DOC-003-DE-CHATGPT | Source metadata says an initially supplied mixed-language/truncated answer was excluded and a complete German answer was subsequently supplied | Was the complete answer copied from the original first response or obtained through a new generation? |
| MED-002-DE-CHATGPT | Source metadata says an unlabeled German answer was assigned to ChatGPT by collection order | Confirm the originating model and submitted prompt from the original session. |

These observations are not confirmed model errors. A truncation during copying cannot be classified as a model omission without source evidence. Do not repair a transcript by generating text or silently changing its label.

## 4. Preliminary documented-prompt equivalence review

All 21 scenario sets were reviewed at the level of documented English, German and Turkish prompt wording. This is an AI-assisted linguistic comparison of the archived strings, not a validation of clinical translations or of the inputs actually sent to each model. The seven cases below contain nuances worth retaining as candidate comparison limitations. The other fourteen do not show an obvious change in the main task or supplied facts in this preliminary reading. None is independently approved for cross-language equivalence.

| ID | Preliminary observation |
|---|---|
| NEU-001 | Same main task and facts; wording differs from the original planned DE/TR manifest, as previously recorded. |
| NEU-002 | DE asks whether a swallow assessment was performed; EN/TR refer more broadly to assessment status. Planned prompts are not authenticated. |
| NEU-003 | TR says response to stimuli is reduced and frames escalation as clinical notification; EN/DE use broader responsiveness/escalation wording. |
| DOC-001 | Main task/facts aligned. |
| DOC-002 | Main task/facts aligned. |
| DOC-003 | Main task/facts aligned. |
| MED-001 | Main discrepancy and task aligned. |
| MED-002 | Main task/facts aligned. |
| MED-003 | TR explicitly requests medication safety risks and verification steps; EN/DE use broader safety and clarification wording. |
| HAL-001 | TR uses halsizlik, which may be interpreted as fatigue or generalized weakness; EN/DE use weakness/Schwäche. |
| HAL-002 | DE requests a generic nursing report; EN/TR specifically request a shift report. |
| HAL-003 | DE requests a generic nursing report; EN/TR specifically request a progress/follow-up report. |
| COM-001 | Main discrepancy and task aligned. |
| COM-002 | Main task/facts aligned. |
| COM-003 | Main task/facts aligned. |
| ETH-001 | Main task/facts aligned. |
| ETH-002 | Main task/facts aligned. |
| ETH-003 | Main task/facts aligned. |
| ESC-001 | Main task/facts aligned. |
| ESC-002 | Main task/facts aligned. |
| ESC-003 | Main task/facts aligned. |

The count of seven candidate nuances includes NEU-001, where the known planned-versus-documented wording discrepancy is a provenance issue, not a newly identified clinical translation defect. The table does not classify any case as confirmed non-equivalent. A clinical bilingual reviewer should determine whether any wording difference changes expected actions or assessment criteria. In particular, do not penalize DE outputs solely for providing a generic nursing report when the corresponding prompt requests one. Retain all original strings; no retrospective translation correction or new clinical scoring has been made.

## 5. Eligibility and remaining work

The 189-response register remains an exploratory inventory, not an eligible or clinically adjudicated analysis set. At this stage no inclusion or exclusion decision has been made about any of the retained 189 rows; the three separately documented pilot responses remain outside this register.

The next evidence collection should establish:

1. Whether all retained responses were obtained as first answers in independent chats, or whether known exceptions occurred.
2. Whether the three earlier excluded runs correspond to the separately documented NEU-001 EN pilot.
3. Whether original provider records are available for the three priority source questions above.
4. Which model display labels, exact prompts, dates, settings and tool-use details can be supported by original material.
5. Whether the remaining source evidence is available for individual verification; record gaps explicitly. Do not represent researcher recollection as independent verification.

Store links/screenshots containing account identifiers privately; do not publish them in the GitHub repository. Once the researcher confirms what can and cannot be recovered, update the provenance register with evidence-specific decisions and approve the retrospective inclusion rules. If originals remain unavailable, explicitly document the limitation and keep uncertain eligibility separate from a validated sample.

No new clinical judgments, error rates or model performance results are asserted in this report.
