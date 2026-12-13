# Urban Company Discovery Studio — AI Evidence Log
**Version:** V8.5 · **Audit date:** 12 December 2026  
**Status:** Public access, saved analysis, live single-review Groq classification (earlier run), live research assistant (earlier run), aggregate answer and MVP v2.9.3 checkout have been verified. Historical tests are retained below. Collection permission and final PDF verification remain open.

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

## Human validation — completed 12 December 2026

Fixed 20-review sample, joined by review ID to the saved offline Codex labels (None normalized to No issue). The fellow initially supplied 19 manual labels in the validation workbook. Originally recorded blind agreement was **16/19 (84.21%)**. The fellow reported accidental dropdown choices on items 1, 3 and 7; the corrected choices were supplied after model labels were revealed. Item 18 was then supplied by the fellow as No issue. Final coverage is 20/20 and corrected agreement is 20/20, **not a fresh blind accuracy estimate**. The original workbook is retained separately.

| # | Review ID | Evidence summary | Original human | Corrected human | Saved AI | Final |
|---|---|---|---|---|---|---|
| 1 | e44b4309-bd37-4cca-89b2-ad6f8ad128ab | Blocked new support chat | Customer support | App usability | App usability | Match |
| 2 | 94ec5d26-d7cd-40dd-a356-7c203ab85c2c | Positive app/service | No issue | No issue | No issue | Match |
| 3 | bc610e65-98e5-46d0-aab8-522df4d89919 | Unspecified unprofessional experience, uninstalling | Professional behaviour | Other | Other | Match |
| 4 | 5871855e-dc15-4ebf-a97d-84fe51edc683 | Positive purifier and support | No issue | No issue | No issue | Match |
| 5 | 2004f2d7-3568-4d05-9502-f515df4eb6dc | High price | High prices | High prices | High prices | Match |
| 6 | f1eb5427-1640-4c0f-ad31-9a3c5deb9abe | Positive support | No issue | No issue | No issue | Match |
| 7 | d22b1f96-4906-42e4-ae4d-7003f6d401e8 | Remote area availability | Service quality | Availability | Availability | Match |
| 8 | f03e79b4-8db7-4e23-ad54-39994150b819 | Positive feedback | No issue | No issue | No issue | Match |
| 9 | 102bdd23-f797-4048-b128-9893f9808f9d | Positive feedback | No issue | No issue | No issue | Match |
| 10 | 5ec5c62a-e6fe-4831-b7d2-62804e924274 | Positive pest control | No issue | No issue | No issue | Match |
| 11 | a1ea1fe8-9e7f-4823-a616-83357908ae80 | Positive professional | No issue | No issue | No issue | Match |
| 12 | 17f1f4a9-9bfc-4a83-8ed5-954452d5ae45 | App icon not updated | App usability | App usability | App usability | Match |
| 13 | 77be9460-80ce-4214-9c37-9a03d24dd270 | Positive service | No issue | No issue | No issue | Match |
| 14 | c9febe5b-1977-4378-81a3-e6c4edfff786 | Positive provider | No issue | No issue | No issue | Match |
| 15 | d0e46da6-2310-4131-a1a5-ad9d8a7f3fe1 | Positive service | No issue | No issue | No issue | Match |
| 16 | 46469ba1-e776-40fb-a3b2-579a2b3e25df | High carpentry fee | High prices | High prices | High prices | Match |
| 17 | 98d5187a-e64e-414a-ba2b-d7e45615d034 | Positive app | No issue | No issue | No issue | Match |
| 18 | b257a2d6-ad2a-45f6-840d-170a673f16f8 | v good 👍 | Pending | No issue | No issue | Match |
| 19 | de4e0aee-4722-44e5-9ac6-78cc6eff5e3a | Professional lacks expertise | Service quality | Service quality | Service quality | Match |
| 20 | 28b95b12-d029-4915-8a0d-9b5e9e5116be | RO purifier fault and support barrier | Product reliability | Product reliability | Product reliability | Match |

## Three approved AI output corrections (outside golden set)

The assistant identified these from the saved export and the fellow approved all three on 12 December. These are separate audit examples, not additional blind labels. The original saved output is unchanged; suggested improvements are not claimed to be deployed.

| Review ID and original evidence | Saved output | Approved correction and reason |
|---|---|---|
| ed70b9b8-3b53-4385-8821-dff6f17c7223 — payment deducted, booking not received, explicitly asks for refund | Primary Other; secondary Refund | Primary Refund; prefer the explicit specific issue to generic Other. |
| 484f3092-549f-47ca-9e13-947508511c48 — "Booked twice for carpenter who never came" | Actual repeat; Availability | Repeated attempts, no completed repeat established; retain availability. Separate booking attempts and completions. |
| 7a7f218d-a409-4251-8163-0194606437c9 — recommends local providers, uninstalling the app | Retention Unknown; repeat Unknown; switching Unknown; meaningful False | Negative repeat intent and local-provider preference; meaningful retention signal, no actual switch established. Recognize colloquial churn language. |

These purposively selected cases illustrate failures; they are not an error-rate estimate.

## Production checks

Chrome Incognito opened the public V8.5 dashboard without a sign-in prompt and displayed 1,500 of 1,500 classified reviews. Visitor tests opened all ten pages at a 390-pixel viewport. Ten downloaded chart images decoded as nonblank PNGs. The review CSVs matched the source on all 1,500 IDs, review texts and ratings. Manual validation and Evidence Log exports passed a session-only test with a clearly marked QA label. A new session returned to zero comparisons.

Release-code checks for the December 11 retrieval fix used the full dataset. The major-issues question counted primary and secondary labels across all 1,500 reviews. Customer support appeared in 197 (13.1%). The combined AC refund query returned one review matching both topics, ID `8ca904b9-96ee-49a3-b4cd-8de46fe2cbe3`. A standalone AC query returned 15 and an unrelated term returned zero. [Retrieval fix](https://github.com/VikasShrivastav057/urban-company-discovery-studio/commit/06ba5a3feac37a60b787ddd15769508d5c8d0a6b)

Live Groq generation returned a credential or model-access error during browser testing. The saved-evidence response worked. The prior browser test predated the completed human validation above.

A separate Cloud Browser opened the public V8.5 Overview and showed 1,500 of 1,500 analyses, 937 positive ratings, and 497 negative ratings (the latter counts reconcile to the displayed star breakdown). The Cloud Browser session ended before displaying the two new retrieval answers. Those two results have release-code verification only.

| Page | Acceptance evidence |
|---|---|
| Overview | All four cards opened their details. The positive and negative cards returned 937 and 497 reviews. |
| AI analysis | The production export contained all 1,500 saved classifications. Real-provider batch, pause and retry still need working Groq access. |
| Research insights | The AC filter yielded 10 analysed, 0 explicit barriers and 9 meaningful reviews. All three cards opened details or an empty-state explanation. |
| Customer behaviour | Four repeat-statement groups reconciled to 1,500. |
| Opportunity discovery | Scope controls returned 1,449 core-focused records, 51 explicit InstaHelp mentions and 1,500 overall. The export contained 15 problems. |
| Primary research | Five supplemental accounts exported. Both upload controls accepted and independently cleared sample data. |
| Evidence explorer | The one-star filter returned 454 reviews. A search with no matches returned zero. |
| Research assistant | Saved evidence answered visitor questions. Live Groq generation failed. |
| Manual validation | The 20-row blind download, session-only QA label, comparison and CSV export worked. The completed independent workbook assessment is documented above. |
| Evidence log | Downloaded Markdown reflected the session-only test correction. A new session showed zero comparisons. |

Mobile checks used a 390 × 844 viewport for all ten pages and a 360 × 800 viewport for the AC view. Physical devices, every chart point, repeated toolbar controls and every filter combination remain unverified.

[Discovery Engine](https://urban-company-discovery-studio.streamlit.app/) · [Source repository](https://github.com/VikasShrivastav057/urban-company-discovery-studio)

## Latest independent cloud-browser QA (December 2026)

The previously reported Groq failure is superseded for the batch classification path by a successful fresh run; other Groq workflows have not been retested. On the public V8.5 engine, selected `openai/gpt-oss-20b` via Groq, batch size 1, and clicked Analyse next batch once. Analysed 0 → 1, pending 1,500 → 1,499, failed 0 → 0. Review ID `de915313-70c2-4048-aaca-68959013a2f9`, text "bad service", category Other, pain Service quality, evidence "bad service". This verifies functionality for one review, not accuracy or fresh classification of all 1,500. [Live run](https://agent.tinyfish.ai/runs/d2ceee0d-86e8-4b9f-861b-3b61a43a092e). [Dashboard run](https://agent.tinyfish.ai/runs/57d0ade3-0605-4393-92b8-327c3aae9f4e) confirmed public access, saved analysis and navigation; the export was clicked without error, but its downloaded file was not inspected in that run.

| MVP browser check | Observed result | Evidence |
|---|---|---|
| Public access and shoulder massage lookup | Passed; three matching packages, catalogue prices, duration and source links | [Run](https://agent.tinyfish.ai/runs/2da98750-16c4-4fd3-9b63-451e703e929a) |
| No need and injury prompts | Passed; no paid service suggested in both cases; carousel navigation worked | [Run](https://agent.tinyfish.ai/runs/3587b515-5ddb-4bf0-8402-039d5f8846ad) |
| Previous bookings | Passed core flow; fictional service added, 0→1, view, customize prefill, remove, 1→0 | [Run](https://agent.tinyfish.ai/runs/873e4a27-ddf4-412b-bbed-93382eb0ab68) |
| Two-package comparison | Passed; scope, price, duration, add-on warning, source link, remove | [Run](https://agent.tinyfish.ai/runs/bf0ad93a-dd12-4855-8a18-fcb5c214b29f) |

The current official prices and destination links were not independently verified; not all categories, reset, three-package limit or MVP mobile interactions were tested. No real booking or account action was attempted. These automated technical checks do not count as human usability sessions.

[Primary research and full test results](PRIMARY_RESEARCH_SUMMARY.md): eight anonymous records, six recent, 16 lifetime completed bookings. Four reported repeat bookings; three confirmed fresh repeat work; C3 fresh repeat not confirmed; C2 observation window incomplete; C8 no repeat and no subsequent need within 90 days. Strict target fit varies. Three researcher-reported customer tests: haircut and cleaning succeeded, washing machine repair failed (2/3). Feedback: improve repair coverage and descriptions. Post-fix independent browser retest: 3/3 queries returned prices, durations, scope and source links ([run](https://agent.tinyfish.ai/runs/5d99e4fd-3edf-4ece-a006-c4c99ff19aab)); official source prices and destinations not independently verified. Customer retest: C6 and C7 explicitly satisfied; C7 found correct recommendation within a few seconds; C8 reported better details and wants full information on official website, satisfaction not explicitly answered. No timed baseline, observed lift, or independent human observation.

Final browser acceptance check ([run](https://agent.tinyfish.ai/runs/a95fd444-bcd1-44ff-a430-52a48358a054)): public access, category carousel, repair query, price/duration/scope, adding to comparison, clear search, unsupported-query abstention, and Book Again navigation passed on desktop. The browser did not support mobile viewport resizing or emulation. MVP mobile layout, horizontal overflow and clipped controls remain unverified; do not label this mobile QA as passed. Slide 9 updated and saved with iteration results.

## Final checkout and source-link audit
MVP v2.9.2 live desktop checkout preview passed on men's haircut: ₹259, 30 minutes, review → illustrative preferred date/time → simulated payment summary → return to results. Official handoff present but not clicked. No actual payments, bookings or reservations. [Browser evidence](https://agent.tinyfish.ai/runs/67bf6669-bd3d-4bfd-b231-8a3602220e38). Code commit 143a750a062837da84b539b0907697dc66c0e211.

All 25 catalogue source destinations, including the Delhi NCR overview, returned relevant public indexed Urban Company pages after AC link normalization (original trailing-slash URL not accessible in the search tool; canonical no-slash URL returned AC Service & Repair). Commit ddf654fc90acb4e0c05858c4b64ceac39e32080f. Cached pages were 4–5 months old; home-cleaning charges and durations differed from the saved December catalogue snapshot. These are source-destination checks, not live checkout or price validation. Keep snapshot notices and confirm current official price, duration and availability. No logged-in pages or actual orders. Live mobile viewport testing remains unverified due to browser limitations. AI provider mitigation: deterministic catalogue fallback with explicit unavailability notice, manual browsing, clarification or abstention. Strict target fit for the third tested user still unconfirmed.

### Mobile follow-up
The fellow reports that mobile testing is complete and the MVP works on their phone. Device, viewport, individual steps and screenshots were not supplied; this is researcher-reported mobile confirmation, not independent mobile emulation or comprehensive device coverage. The prior desktop browser limitation remains documented.

### Final primary research alignment (researcher-reported)
12 customer records, nine clearly recent plus C12 at approximate 5–6 month recency; approximately 25–27 lifetime completed bookings among those ten. Five reported interviews align with the primary selection-friction segment: C2, C6, C9, C10, C12. C10 reported another need (home cleaning) after AC service, no repeat and confusing partial services. C12 reported occasional selection difficulty, repeat for availability, no local consideration; exact dates, chronology and fresh completion are unconfirmed. Both repeat/non-repeat experiences and multiple categories represented, with variable interview depth. Seven total MVP testers, three reported primary-target tests, 6/7 initial and 7/7 latest reported matches across releases. No measured retention lift or independent human timing. See PRIMARY_RESEARCH_SUMMARY.md for full evidence. Mobile functionality confirmed by researcher, not independent device coverage.

## Final release regression audit — 13 December 2026
Earlier signed-out acceptance run https://agent.tinyfish.ai/runs/391f0220-7347-48e0-9307-583a7c6ae805 verified live AI research assistant, kitchen scope matching, explicit no-need abstention, unsupported car/bike repair rejection and AC demo checkout. It exposed two issues: broad issue question used four retrieved reviews instead of the full classified set; a non-blocking NotFoundError fragment appeared at the schedule step. Fixes: broad aggregate routing and explicit cohort-metric abstention (commit b0cde20d2146668ca094efcb47c7b681ab4802dd); in-page checkout with reset schedule state (commit b02612b143b04696862f0b63a0b1b351b0a691a3). Eight source-level routing examples passed the equivalent predicate check; this is not comprehensive Python unit testing.
Latest independent signed-out browser regression https://agent.tinyfish.ai/runs/22ee1e92-8e51-4dd4-9ba6-55c7e6fcae6e confirmed both changes live. Exact broad question returned full 1,500 classified records; multi-label counts: support 197 (13.13%), availability 168 (11.20%), service quality 127 (8.47%), cancellation 99 (6.60%), high prices 85 (5.67%), trust 75 (5.00%), unexpected charges 74 (4.93%). Actual 90-day cohort rate not supplied because unavailable. MVP v2.9.3 kitchen grease search returned cabinets, tiles and sink cleaning starting ₹649, 1h45m, scope stated. In-page three-step preview completed, schedule changed and results retained on return. No critical failure or recurrence of the earlier schedule error reported in this run; root cause not independently established, exhaustive browser coverage not claimed. Unmatched query correctly returned no verified option; this was not a new no-need scenario (earlier run covers that). No payment, real slot, booking, message or account action. No new provider batch run; earlier live one-review success remains evidence. Latest seven customer usability sessions were across prior versions; not new v2.9.3 human tests. Final slide refinements: illustrative August 2026 anchor month, explicit root-cause hypothesis, next-iteration service detail improvements. Collection method and permission basis, survey test/duplicate screening, exact participant dates, current external prices and final PDF checks remain unverified. Do not certify full compliance until required evidence is available.

### Collection-method provenance (recovered project conversation, 9–10 December 2026)
- Tool: Google Colab, Python, google-play-scraper; pandas/openpyxl for export.
- Initial documented example: `reviews("com.urbanclap.urbanclap", lang="en", country="in", sort=Sort.NEWEST, count=150)`.
- Subsequent example: 50-review batches with returned continuation tokens, deduplication by `reviewId`, newest-first sorting, CSV/XLSX export. Its documented target was 150, not 1,500; the conversation records a reported 150-review collection and later use of a 1,500-review CSV. The saved export and QA establish 1,500 unique IDs and 1,216 distinct texts dated 8 November–8 December 2026. They do not independently prove the exact scaled-up collection execution.
- The described workflow targets public Google Play reviews rather than authenticated Urban Company pages. Original final notebook, execution logs, library version, collection timestamp and permission basis remain unverified. Public accessibility is not evidence of authorization for automated collection; do not infer absence of restriction bypass. Source: https://play.google.com/store/apps/details?id=com.urbanclap.urbanclap .
