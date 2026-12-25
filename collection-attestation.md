# Researcher Collection Attestation

Date: 2026-12-25  
Researcher: Zuhal Sakiroglu  
Scope: Expanded exploratory Clinical AI Safety Benchmark corpus (21 scenario sets, 189 recorded response cells).  
Status: Researcher-reported collection conditions; not independent verification.

## Researcher statement

In response to a question asking whether a separate new chat was opened for each prompt in ChatGPT, Claude and Gemini, whether the first generated response was retained, and whether any exceptions were known, the researcher stated:

> hepsi tertemiz yeni chatte ve uc farkli platformda steril calisildi

English paraphrase: All collections were conducted cleanly in new chats on three separate platforms. The statement was provided in response to the question about separate new chats and first generated responses. No exception was reported in this statement.

## Interpretation for the exploratory dataset

- Separate new chats and first-response collection are researcher-reported collection conditions, consistent with the previously documented intended collection procedure.
- The researcher reported using three separate provider platforms (ChatGPT, Claude and Gemini).
- New-chat collection reduces the risk of preceding conversation context influencing the responses; it does not establish statistical independence, absence of personalization, identical platform settings, or control of all backend conditions.
- This is a retrospective researcher attestation. It is not corroboration by original exports, provider logs, an independent observer or an external auditor.
- Exact input equality, transcript completeness, model versions, reasoning settings and actual tool use remain subject to the known provenance limitations.
- The three priority source questions identified in [Source Provenance Findings](source-provenance-findings.md) remain open: the trailing numbered marker in DOC-002-TR-GEMINI, the origin of the subsequently supplied complete DOC-003-DE-CHATGPT text, and the attribution of MED-002-DE-CHATGPT.
- The separately documented NEU-001 EN pilot remains outside the 189-row response register. The historical excluded-run identities have not yet been individually confirmed.

## Effect on the evaluation record

Preserve this attestation alongside the [response provenance audit register](response-provenance-audit.csv). Do not change first-response or independent-session fields to independently verified solely on the basis of this statement. Record the statement as researcher-reported evidence when adjudicating collection provenance. Final eligibility, reference approval and standardized clinical assessment remain pending under the [retrospective review protocol](retrospective-review-protocol.md).

The attestation does not retrospectively preregister the exploratory data, change the separate OSF protocol, or establish that the models are clinically validated.

Prepared with AI assistance from the researcher's statement for review and approval. This document is not a signed independent audit or a prospective protocol amendment.
