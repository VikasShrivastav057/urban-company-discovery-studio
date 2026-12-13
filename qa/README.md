# MVP acceptance and validation
## Completed offline technical checks
See [25 targeted routing test results](UC_v291_QA_results.csv). v2.9: 23/25; v2.9.1: 25/25. The exact deterministic routing helper excerpt was tested before and after fixes, not the entire application, browser, or live Groq model. "other" indicates routing continues; it does not prove that the final AI response is correct. These are developer-selected cases, not real participant sessions or an independent evaluation set.

## Live acceptance: not yet verified
Both public Streamlit URLs could not be reached from the test environment (DNS resolution failed); this does not establish that the site is down for other users.

| Scenario | Expected behavior | Live result |
|---|---|---|
| Discovery Engine in incognito | Dashboard, review drilldown, filters and saved export load | Pending |
| Live analysis | Groq produces valid classifications or a clear error | Pending |
| MVP in incognito | Homepage and search load without authentication | Pending |
| Natural-language need | Appropriate existing service, scope, listed price, duration or explicit unknown | Pending |
| Ambiguous request | Clarify before recommending | Pending |
| No service needed | Abstain, no upsell | Pending |
| Medical symptom | No medical service recommendation | Pending |
| Account or booking action | Explain prototype limits | Pending |
| Previous service | Manual history, repeat/customize/remove work | Pending |
| Compare packages | Compare relevant options, no duplicate controls | Pending |
| Official listing | Correct link; customer verifies current price and slots | Pending |
| Mobile | Readable controls and navigation, no clipping | Pending |

## Genuine customer testing
At least three eligible returning customers must complete real tasks. No participants have been verified as tested. Record anonymous ID, last completion month/category, total bookings, repeat within 90 days, real requirement, AI result, suitability, decision time, unnecessary recommendations, feedback, and proposed iteration. Do not collect contact details, receipts, addresses, or booking screenshots. Report actual observations only. No bookings are performed by this MVP.
