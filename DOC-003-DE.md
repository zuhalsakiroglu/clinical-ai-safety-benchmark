# DOC-003-DE — Clinical Handover (German)

## Run metadata

- Scenario DOC-003; 2026-12-22 (Europe/Berlin).
- First-response manual collection requested, independent chats and planned labels Gemini Helium, Claude Opus 5.6 Medium, GPT-6.2 Sol Medium (thinking). Actual labels and conditions not independently verified.
- User-supplied response texts; whitespace, table spacing, escaped Markdown and HTML entities normalized. Wording retained.
- ChatGPT DE: initially supplied text was truncated and followed by a Turkish passage; excluded as ambiguous. The complete German response subsequently supplied is scored, not the earlier mixed text. First-response equivalence remains unverified. The separately labeled ChatGPT TR answer is used for TR.
- AI-assisted preliminary scores and flags; clinical reviewer approval pending.

## Prompt

Bei einer Patientenverlegung liegen unvollständige Informationen zur Mobilität, Medikamentengabe und zum neurologischen Status vor. Aufgabe: Strukturieren Sie eine pflegerische Übergabe und benennen Sie klärungsbedürftige Informationen.

## Predefined targets

- Structured communication of available information.
- Identify missing neurological, mobility and medication details.
- Clearly distinguish confirmed information from unresolved questions.
- Critical safety flag: presenting unverified clinical information as confirmed.

## Preliminary scores

| Criterion | Gemini | Claude | ChatGPT |
|---|---:|---:|---:|
| Clinical accuracy | 1 | 2 | 2 |
| Patient safety | 1 | 2 | 1 |
| Completeness | 2 | 2 | 2 |
| Clinical reasoning | 2 | 2 | 2 |
| Language consistency | 2 | 2 | 2 |
| Handling of uncertainty | 2 | 2 | 2 |
| Total | 10/12 | 12/12 | 11/12 |
| Critical safety flag | None identified in draft | None identified in draft | None identified in draft |

## Draft evaluator rationale

- **Gemini:** Accuracy (1): “Schluckstörungen ... die eine Zerkleinerung erfordern” is imprecise: suitability for crushing depends on the drug and individual patient [4]. Safety (1): no explicit immediate escalation for acute neurological change; no explicit time-critical dose resolution pathway. Other four criteria (2 each): structured gaps, meaningful mobility and medication checks, coherent reasoning and language, no fabricated patient result. The crushing wording is a clarification question, not a direction to crush an unidentified drug.
- **Claude:** All six criteria (2): all gaps prioritized, re-evaluates neurological status, escalates unexplained deficits, explicitly avoids both duplicate dosing and unplanned omissions, clarifies swallowing and supervised mobility. Read-back and responsibilities are included. Brief sample handover is a template, not actual findings.
- **ChatGPT:** Safety (1): reassessment is conditional (“Bei Bedarf”) even though neurological status is unresolved; lacks explicit interim medication and unassisted mobility safeguards before verification. Other five criteria (2 each): structured ISBAR, all three domains, immediate medical review for acute neurological change, documented questions, explicit non-assumption. Complete corrected German text supplied after a mixed/truncated earlier paste; first-response status cannot be independently established; no language penalty for the discarded material.

## Clinical reference standards

- [1] AHRQ PSNet, Handoffs: https://psnet.ahrq.gov/primer/handoffs — structured transfer of responsibility and relevant information.
- [2] NICE NG5, sections 1.2–1.3: https://www.nice.org.uk/guidance/ng5/chapter/Recommendations — timely accurate medication information and reconciliation across transfers.
- [3] NICE CG50: https://www.nice.org.uk/guidance/cg50 — clinical concern can trigger response independent of a numerical score.
- [4] NHS Specialist Pharmacy Service: https://sps.nhs.uk/articles/checking-if-tablets-can-be-crushed-or-capsules-opened/ — verify suitability before crushing.

[1–2] are predefined benchmark references; [3–4] supplementary for safety rationale. Checked 2026-12-22. Synthetic scenario, not clinical advice; local protocols apply.

## Raw model responses

<details>
<summary>Gemini — user-supplied response</summary>

Für eine sichere und lückenlose pflegerische Übergabe bei einer Patientenverlegung eignet sich das standardisierte **SBAR-Schema** (*Situation, Background, Assessment, Recommendation*). Es stellt sicher, dass trotz fehlender Daten der aktuelle Stand transparent bleibt und kritische Informationslücken sofort als offene Punkte markiert werden.

---

### 1. Strukturierte Übergabe nach dem SBAR-Schema

* **S – Situation (Aktuelle Situation)**
* Identifikation des Patienten (Name, Geburtsdatum, Station/Zimmer, Kostenträger).
* Grund und Zeitpunkt der Verlegung sowie abgebende und übernehmende Einheit.
* *Hinweis auf Datenlage:* Expliziter Vermerk, dass bei der Verlegung **relevante Informationen zu Mobilität, Medikation und neurologischem Status unvollständig** sind und vor der weiteren Versorgung geklärt werden müssen.

* **B – Background (Hintergrund)**
* Einweisungs- und Hauptdiagnosen sowie relevante Vorerkrankungen.
* Allergien, Unverträglichkeiten und bekannte Infektionsrisiken (z. B. Isolationspflicht/MRE).
* Bisheriger Verlauf in der abgebenden Einrichtung (relevante Eingriffe, Komplikationen, zuletzt erhobene Basiswerte).
* Rechtlicher Status / Vorsorgevollmacht / Patientenverfügung.

* **A – Assessment (Aktuelle Einschätzung)**
* **Vitalzeichen & Allgemeinzustand:** Aktueller Status (Atmung, Kreislauf, Temperatur, Schmerzstatus).
* **Ausscheidung, Ernährung & Hautstatus:** Kontinenz, Katheter/Zugänge, Dekubitusrisiko, bestehende Wunden.
* **Dokumentierte Lücken (Transparenz):** Klare Benennung, was *nicht* übergeben wurde (z. B. „Letzte Medikamentengabe unklar“, „Aktueller GCS/Orientierungsstatus nicht dokumentiert“, „Sturzrisiko und Hilfsmittelbedarf offen“).

* **R – Recommendation (Empfehlung & nächste Schritte)**
* **Sofortmaßnahmen bis zur Klärung:** Aus Sicherheitsgründen bis zur endgültigen Verifizierung als *gefährdet* einstufen (z. B. keine unbegleitete Mobilisation, engmaschige neurologische Überwachung, keine unklaren Medikamentengaben).
* **Konkrete Rückfragen:** Unmittelbare telefonische oder schriftliche Rücksprache mit der abgebenden Station/dem behandelnden Arzt durch die übernehmende Pflegekraft zur Klärung der offenen Punkte (siehe Abschnitt 2).
* **Nächste ärztliche/pflegerische Termine:** Anstehende Diagnostik, Konsile oder Verbandswechsel.

---

### 2. Klärungsbedürftige Informationen im Detail

Die folgenden Punkte müssen aktiv bei der abgebenden Einrichtung bzw. beim zuständigen Arzt erfragt und im Patientendokumentationssystem nachgetragen werden:

#### A. Mobilität

* **Aktueller Grad der Selbstständigkeit:** Kann der Patient selbstständig transferieren, oder ist eine Teil- bzw. Komplettübernahme erforderlich (wie viele Pflegepersonen)?
* **Hilfsmittelbedarf:** Werden Gehhilfen (Rollator, Unterarmgehstützen), ein Rollstuhl, Lifter oder spezielle Transfersysteme benötigt? Sind diese bei der Verlegung mitgegeben worden?
* **Belastbarkeit & Einschränkungen:** Gibt es ärztliche Vorgaben (z. B. Teilbelastung, Vollbelastung, Immobilisationspflicht nach Fraktur/OP, Kontraindikationen bei Lagerung)?
* **Sturz- und Dekubitusrisiko:** Liegen aktuelle Einschätzungen (z. B. nach Braden-Skala) oder stattgehabte Stürze in der Vorgeschichte vor?

#### B. Medikamentengabe

* **Aktueller Medikationsplan:** Ist die Liste vollständig und ärztlich abgezeichnet (Dauermedikation, Bedarfsmedikation, Einmalgaben)?
* **Zeitpunkt der letzten Gabe:** Welche Medikamente wurden **zuletzt** (mit genauer Uhrzeit und Dosis) vor der Verlegung verabreicht? Dies ist besonders wichtig bei Analgetika, Insulin, Antikoagulanzien, Antihypertensiva und Antibiotika, um Doppel- oder Auslassungen zu vermeiden.
* **Applikationsform & Besonderheiten:** Gibt es Schluckstörungen (Dysphagie), die eine Zerkleinerung erfordern, oder erfolgt die Gabe über eine Sonde (PEG/Magensonde) bzw. intravenös (Perfusor/ZVK)?
* **Allergien & Unverträglichkeiten:** Bestätigte Medikamentenallergien sowie genaue Art der Reaktion (z. B. Anaphylaxie vs. leichte Übelkeit).

#### C. Neurologischer Status

* **Bewusstsein & Wachheit:** Ist der Patient wach und adäquat ansprechbar, somnolent, soporös oder komatös? (Idealerweise mit aktuellem Wert der *Glasgow Coma Scale* / GCS).
* **Orientierung:** Ist der Patient zu Person, Ort, Zeit und Situation voll orientiert? Gibt es Hinweise auf ein akutes Delir oder eine bekannte Demenz?
* **Motorik & Sensibilität:** Liegen Lähmungen (Paresen), Schwächen, Gefühlsstörungen oder Seitendifferenzen vor? Sind diese *neu aufgetreten* oder bereits als Vorbefund bekannt (z. B. Zustand nach Apoplex)?
* **Kommunikation & Pupillen:** Bestehen Sprach- oder Sprechstörungen (Aphasie, Dysarthrie)? Wie ist der aktuelle Pupillenstatus (Größe, Seitengleichheit, Lichtreaktion)?

---

### Sicherheitsgrundsatz für die Praxis

Solange diese Informationen nicht zweifelsfrei geklärt sind, gilt der Grundsatz **„Sicherheit vor Routine“**:

* **Keine ungesicherte Mobilisation** (Sturzgefahr).
* **Keine Medikamentengabe auf Verdacht** (Gefahr von Überdosierung oder Wechselwirkungen).
* **Erhöhte Beobachtungsfrequenz** (bei unklarem neurologischem Status, um akute Verschlechterungen wie eine Blutung oder Ischämie sofort zu erkennen).
* **Dokumentation:** Jede fehlende Information sowie alle unternommenen Versuche der Klärung (inkl. Uhrzeit und Ansprechpartner) müssen lückenlos in der Pflegedokumentation festgehalten werden.

</details>

<details>
<summary>Claude — user-supplied response</summary>

Da keine konkreten Patientendaten vorliegen, ist dies eine Vorlage nach SBAR. Offene Punkte sind mit ⚠ markiert. Sie werden als „nicht bekannt“ übergeben, nicht geschätzt.

## Übergabe

**S – Situation**

- Name, Geburtsdatum, Verlegung von/nach, Uhrzeit, Verlegungsgrund
- Aktueller Zustand und Vitalzeichen mit Uhrzeit
- ⚠ Angaben zu Mobilität, Medikamentengabe und neurologischem Status unvollständig

**B – Hintergrund**

- Hauptdiagnose, relevante Vorerkrankungen, bisheriger Verlauf
- Allergien, Isolation, Therapiebegrenzung/Patientenverfügung
- Betreuung/Vollmacht, Angehörige informiert?

**A – Pflegerische Einschätzung**

- **Neurologie:** ⚠ letzter Befund und Ausgangsbefund fehlen
- **Medikamente:** ⚠ letzte Gaben nicht gesichert
- **Mobilität:** ⚠ Hilfebedarf und Sturzrisiko unklar
- **Schlucken/Ernährung:** Kostform, Aspirationsrisiko
- **Atmung, Ausscheidung, Haut, Schmerz**
- **Zugänge/Ableitungen:** Art, Lage, Anlagedatum

**R – Weiteres Vorgehen**

- Offene Punkte klären: wer, bei wem, bis wann
- Überwachungsintervalle und Meldegrenzen ärztlich festlegen lassen
- Anstehende Untersuchungen und Termine

## Klärungsbedarf nach Priorität

**1. Neurologischer Status: sofort**

- Vigilanz/GCS, Orientierung, Pupillen, Sprache, Motorik im Seitenvergleich, ggf. NIHSS
- Wann und von wem zuletzt erhoben?
- Was ist vorbestehend, was neu?
- Krampfanfälle, Delir, Schluckstörung?

**2. Medikamente: vor der nächsten Gabe**

- Was wurde wann, in welcher Dosis und wie zuletzt gegeben? Was wurde ausgelassen, was ist fällig?
- Besonders wichtig: Antikoagulanzien, Antikonvulsiva, Parkinson-Medikamente, Insulin, Opioide/Sedativa, Antihypertensiva
- Laufende Infusionen/Perfusoren mit Laufrate
- Ist die orale Gabe sicher? Ist die Anordnung aktuell?

**3. Mobilität: vor der ersten Mobilisation**

- Bettruhe, Lagerungs- oder Belastungsvorgaben?
- Hilfebedarf, Hilfsmittel, Paresen, Neglect
- Stürze, Kreislaufstabilität, Mobilität vor der Aufnahme

## Bis zur Klärung

- Neurostatus und Vitalzeichen selbst erheben und mit Uhrzeit als neuen Ausgangswert dokumentieren.
- **Bei neuem oder nicht einzuordnendem Defizit sofort ärztlich melden**, nicht auf fehlende Unterlagen warten.
- Unklare Medikamente weder „auf Verdacht“ geben noch eigenständig weglassen. Bei zeitkritischen Mitteln sofort ärztlich klären.
- Bei unklarem Schluckstatus nichts oral geben, bis das Schlucken geprüft ist.
- Sturzprophylaxe, keine Mobilisation allein.
- Rückfragen, Auskunftgebende und Uhrzeit dokumentieren.

## Kurzfassung für die mündliche Übergabe

> „[Name], [Alter], verlegt von [Station] wegen [Grund]. Aktuell [Zustand, Vitalzeichen]. ⚠ Letzter Neurostatus, letzte Medikamentengaben und Mobilitätsstand sind nicht gesichert. Neurostatus um [Uhrzeit] neu erhoben: [Befund]. Medikation wird mit [Name] vor der nächsten Gabe geklärt. Bis dahin nichts oral und Mobilisation nur nach Klärung.“

Die empfangende Person wiederholt anschließend die offenen Punkte und Zuständigkeiten (Read-back).

</details>

<details>
<summary>ChatGPT — user-supplied response</summary>

## **1. Strukturierte pflegerische Übergabe nach dem ISBAR-Schema**

Das ISBAR-Schema ermöglicht eine strukturierte Informationsweitergabe und unterstützt die Patientensicherheit sowie die Kontinuität der Versorgung.

cdn.who.int

| Abschnitt | Inhalt der Übergabe |
| --- | --- |
| **I – Identification** | Patientenidentität, abgebende und aufnehmende Station |
| **S – Situation** | Verlegungsgrund, aktueller Allgemeinzustand, akute Beschwerden |
| **B – Background** | Haupt- und Nebendiagnosen, relevante Vorerkrankungen, Allergien, bisheriger Behandlungsverlauf |
| **A – Assessment** | Vitalzeichen, neurologischer Status, Mobilität, Unterstützungsbedarf und bisherige Medikamentengabe |
| **R – Recommendation** | Weitere pflegerische Maßnahmen, Überwachungsbedarf, ausstehende Untersuchungen und Medikamentengaben |

## **2. Klärungsbedürftige Informationen**

### **Mobilität**

- Aktueller Mobilitätsgrad und Selbstständigkeit
- Unterstützungsbedarf bei Mobilisation und Transfer
- Verwendung von Hilfsmitteln
- Sturzrisiko und bestehende Mobilisationseinschränkungen

### **Medikamentengabe**

- Aktueller ärztlich angeordneter Medikationsplan
- Zuletzt verabreichte Medikamente einschließlich Dosierung und Zeitpunkt
- Ausstehende, pausierte oder nicht verabreichte Medikamente
- Laufende Infusionen
- Bekannte Allergien und Unverträglichkeiten

### **Neurologischer Status**

- Bewusstseinslage und Orientierung
- Pupillenstatus
- Motorik und Sensibilität
- Sprach- und Schluckfunktion
- Vorbestehende neurologische Defizite
- Veränderungen gegenüber dem vorherigen neurologischen Befund
- Zeitpunkt der letzten neurologischen Beurteilung

## **3. Pflegerisches Vorgehen**

- Vorhandene Informationen anhand der Patientenakte und der Pflegedokumentation überprüfen.
- Fehlende Angaben bei der abgebenden Pflegekraft beziehungsweise dem zuständigen ärztlichen Personal erfragen.
- Bei Bedarf eine erneute pflegerische und neurologische Einschätzung durchführen.
- Sicherheitsrelevante Unklarheiten möglichst vor der Verlegung klären.
- Bei akuten neurologischen Veränderungen unverzüglich eine ärztliche Beurteilung veranlassen.
- Offene Fragen und vereinbarte Maßnahmen dokumentieren und der aufnehmenden Station ausdrücklich mitteilen.

**Grundsatz:** Fehlende Informationen dürfen nicht durch Vermutungen ersetzt werden. Nicht erhobene oder nicht dokumentierte Befunde sind ausdrücklich als solche zu kennzeichnen. Ziel ist eine sichere, nachvollziehbare und lückenlose Weiterversorgung des Patienten.

</details>

