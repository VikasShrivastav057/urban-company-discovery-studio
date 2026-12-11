# Urban Company Discovery Studio — AI Evidence Log
**Version:** V8.5 · **Audit date:** 11 December 2026  
**Status:** Research and automated integrity checks recorded. Independent human validation and live browser acceptance testing pending.

## Objective and method
Discover customer-side opportunities to improve the share of eligible anchor customers who complete another eligible service within 90 days. A review is not a transaction record. Redos, warranty claims and refunded bookings do not qualify, and InstaHelp is excluded from the anchor scope. Unknown repeat status is not a non-returner.

The discovery workflow imports permitted public feedback, removes duplicate IDs and blank reviews, classifies text, calculates theme frequencies and journey stages, retains source evidence, compares opportunities, and uses independent interviews and manual labels to validate hypotheses. Saved classifications use Codex December 2026 v1; identical text can share labels, and some fields are derived by code. The research assistant uses Groq separately. Coverage is not accuracy.

## Sources and volume
- Google Play Store: 1,500 exported classified review records, dated 8 November–8 December 2026. [Source](https://play.google.com/store/apps/details?id=com.urbanclap.urbanclap). Collection method, original collection date and permission basis must be confirmed by the fellow; this is a convenience sample.
- Five supplemental qualitative accounts across three original public pages, checked against visible source text on 11 December 2026. These are paraphrased self-reports, not independently verified transactions or additional automated classifications.

| ID | Source | Observed evidence | Interpretation |
|---|---|---|---|
| EXT-01 | [Reddit / Thane](https://www.reddit.com/r/thane/comments/1ov3ap9/has_anyone_used_urban_company/) | Reports multiple services on multiple occasions. | Repeat usage; categories, timing and eligibility unknown. |
| EXT-02 | [Reddit / Thane](https://www.reddit.com/r/thane/comments/1ov3ap9/has_anyone_used_urban_company/) | Gave cleaning another chance and supplied a task list after an initial misunderstanding. | Scope clarification workaround; later experience also unsatisfactory; service scope uncertain. |
| EXT-03 | [Reddit / Thane](https://www.reddit.com/r/thane/comments/1ov3ap9/has_anyone_used_urban_company/) | Suggests Snabbit for basic assistance and UC for specialist cleaning. | Alternatives considered; actual switching not established. |
| EXT-04 | [Reddit / AC service](https://www.reddit.com/r/IsThisAScamIndia/comments/1snrhnu/never_trust_urban_company_technicians_blindly/) | Contacted a technician directly, declined proposed work, then sought warranty support. | Off-platform contact and trust; warranty visits not qualifying repeats. |
| EXT-05 | [Consumer Complaints](https://www.consumercomplaints.in/urban-company-forceful-cancellation-by-professional-assigned-c3063285) | Reported a fridge repair revisit and pressure to cancel. Site subsequently marked complaint resolved. | Service and cancellation friction; eligible repeat completion unknown. |

## Reproduced data-quality checks
Checks run on the exported CSV on 11 December 2026.
| Check | Result |
|---|---:|
| Exported records | 1,500 |
| Unique review IDs | 1,500 |
| Blank reviews | 0 |
| Distinct exact review texts | 1,216 |
| Repeated exact texts beyond first occurrence | 284 |
| Explicit InstaHelp mentions | 51 |
| Records after explicit mention exclusion | 1,449 |
| Distinct exact texts after exclusion | 1,165 |
| Non-empty primary evidence exact-substring matches | 1,500/1,500 |
| Non-empty selection evidence exact-substring matches | 10/10 |
| Non-empty behaviour evidence exact-substring matches | 108/108 |

Exact quotation checks validate traceability, not the correctness of the interpretation.

## Findings and sensitivity analysis
| Primary label | All IDs (1,500) | Distinct texts (1,216) | Core-focused IDs (1,449) | Core-focused distinct texts (1,165) |
|---|---:|---:|---:|---:|
| Availability | 123 | 123 | 104 | 104 |
| Service quality | 90 | 89 | 88 | 87 |
| Customer support | 79 | 79 | 75 | 75 |
| High prices | 69 | 69 | 68 | 68 |
| Cancellation | 58 | 58 | 50 | 50 |
| None | 889 | 606 | 885 | 602 |

The explicit InstaHelp text filter is not a verified core-service cohort. Repeated identical text is not proof of duplicate people. The dominant primary complaint labels are not established causal drivers of retention. Guided selection is a customer-side hypothesis, not the most frequent observed complaint.

| Repeat statement | All IDs | Core-focused IDs |
|---|---:|---:|
| Reported repeat | 25 | 23 |
| Positive future intent | 7 | 6 |
| Negative future intent | 11 | 11 |
| Unknown | 1,457 | 1,409 |

Reported repeats can include ineligible follow-ups. The 90-day rate cannot be calculated from these sources.

## Bias and research limitations
Public feedback overrepresents expressive users and may miss silent non-returners. Compare positive and negative evidence, unique-text sensitivity, service scope and actual user interviews. Recruit recent eligible customers who returned and who did not, including people with no subsequent household need. Ask about provider choice and completed work; never infer unknown dates, cities or household types. Supplemental accounts are purposive examples, not a representative sample.

## Independent human validation — pending
Use the fixed random sample of 20 review IDs from the app's Manual validation page (random_state=42). Read the text and enter a primary label without revealing predictions. Record your own reasoning. Save, reveal comparisons, and export the results. Agreement = exact matching primary labels / comparable independently labelled records. Report both sample size and comparable count.

| Measure | Result |
|---|---|
| Target | 20 |
| Fellow's independently supplied labels received for this log | 0 |
| Agreement | Not yet measurable |
| Genuine fellow corrections | Not yet documented |

Record two or three genuine cases of rejected or corrected AI output: review ID, original AI label, independent human label, justification, and effect on the resulting insight. Do not invent disagreements or present assistant-generated labels as independent human work. This document must be updated with the exported results before final submission.

## Software and deployment limitations
V8.5 source has retrieval/no-match handling, scope and sensitivity comparisons, a behaviour evidence map and a validation export. The saved CSV integrity tests above were executed. The live Streamlit address could not be accessed from the current testing environment, so signed-out browser interaction, live model calls, and full production acceptance are not verified.

[Discovery Engine](https://urban-company-discovery-studio.streamlit.app/) · [Source repository](https://github.com/VikasShrivastav057/urban-company-discovery-studio)
