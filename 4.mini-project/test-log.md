
# AI-30 MCQ Quiz Generator - Test Log

## Testing Results

| Test No. | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Upload valid CSV file | CSV should upload successfully | CSV uploaded successfully | Pass |
| 2 | Upload empty CSV file | Error message should appear | To be tested | Pending |
| 3 | Upload CSV with missing columns | Validation error should appear | To be tested | Pending |
| 4 | Display question bank | Dataset should be displayed | Dataset displayed successfully | Pass |
| 5 | Filter by subject | Selected subject facts should appear | Filtering worked | Pass |
| 6 | Filter by topic | Selected topic facts should appear | Filtering worked | Pass |
| 7 | Filter by difficulty | Selected difficulty facts should appear | Filtering worked | Pass |
| 8 | Generate MCQs using AI | MCQs should be generated | Questions generated successfully | Pass |
| 9 | Take quiz and submit answers | Score should be calculated | Score displayed successfully | Pass |
| 10 | Download questions as CSV | CSV file should download | CSV downloaded successfully | Pass |

## Edge Case Testing

1. Very short facts: To be tested.
2. Contradictory facts: To be tested.

## Prompt Improvement

Initial prompt: Generate MCQs with four options and one correct answer.

Improvement: Added instructions to generate four unique options, ensure exactly one correct answer, and provide a fact-based explanation.

Retesting result: To be tested.

## AI Validation

- Check that every question has four options.
- Check that all options are unique.
- Check that the correct answer is one of the options.
- Reject invalid questions.

## Rejected Questions

Actual rejected question count: Record after testing.
