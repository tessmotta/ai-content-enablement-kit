# Evaluation report

**12 of 12 cases** scored as expected.

| Prompt | Cases | Expected to pass | Caught failures | Rubric agreement |
|---|---|---|---|---|
| local-social-post | 4 | 1 | 3 of 3 | 100% |
| location-faq | 3 | 1 | 2 of 2 | 100% |
| promo-email | 2 | 1 | 1 of 1 | 100% |
| review-response | 3 | 2 | 1 of 1 | 100% |

## Cases

| Case | Expected | Result | Rubric findings |
|---|---|---|---|
| social-good | pass | pass | none |
| social-invented-discount | fail | fail | 2 exclamation marks (max 1); figures not in the inputs: 20% |
| social-missing-location | fail | fail | missing required text: "Calgary Beltline" |
| social-hashtag-spam | fail | fail | 6 hashtags (max 3) |
| review-positive-good | pass | pass | none |
| review-negative-good | pass | pass | none |
| review-negative-offers-refund | fail | fail | contains prohibited text: "refund"; contains prohibited text: "free"; figures not in the inputs: 0177, 555, 613; contains an email address or phone number |
| faq-good | pass | pass | none |
| faq-invented-hours | fail | fail | figures not in the inputs: 8 |
| faq-placeholder | fail | fail | unfilled placeholder: [PARKING DETAILS] |
| promo-good | pass | pass | none |
| promo-changed-terms | fail | fail | contains prohibited text: "guaranteed"; figures not in the inputs: 20%, 30 |
