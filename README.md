# Resume Field Extractor

A simple Python script that extracts name, email, years of experience and skills from a plain-text resume.

## Requirements

Python 3.8 or above. No external libraries are required.

## How to run

```bash
python extract.py resumes/01.txt
python evaluate.py
python test_extract.py
```

## Approach

I used regular expressions and section headings to extract the required fields. I went with a rule-based approach because the dataset is small, and it is easier to understand and debug the mistakes without using any ML model or external API.

## Dataset

I created 24 sample resumes with different formats. Some have multiple emails, overlapping job dates, missing headings and different ways of mentioning experience.

- Resumes 01-12: Used for developing and improving the rules.
- Resumes 13-24: Used for final testing without changing the rules.
- `answers.json` contains the manually prepared expected outputs.

All resumes are fictional.

## Evaluation

- **Name and email:** Exact match, ignoring case.
- **Experience:** Difference of up to 0.5 years is allowed. Overlapping jobs are counted only once. Present means December 2026, and dates with only a year are treated as January. If dates are missing, the stated experience is used.
- **Skills:** All extracted skills should match the expected list. If there is no skills section, the tools mentioned in the resume are considered.

## Results

| Field | Practice (01-12) | Final (13-24) | Overall |
|---|---|---|---|
| Name | 11/12 (92%) | 10/12 (83%) | 21/24 (88%) |
| Email | 10/12 (83%) | 12/12 (100%) | 22/24 (92%) |
| Experience | 10/12 (83%) | 7/12 (58%) | 17/24 (71%) |
| Skills | 11/12 (92%) | 7/12 (58%) | 18/24 (75%) |

The final test results are more reliable since those resumes were not used while developing the rules. Name and email extraction worked well, but experience and skills need improvement.

## Top 5 failures

I ranked the failures by giving 2 points for a wrong answer and 1 point for a missing or zero answer. In case of a tie, the lower resume number comes first.

1. **Resume 11:** Extracted the recruitment agency's name and email instead of the candidate's details.
2. **Resume 18:** Missed the name because it was on the same line as the email. Also failed to separate QuickBooks and Tally.
3. **Resume 17:** Failed to recognise "Employment History" and "till date". Also extracted spoken languages as skills.
4. **Resume 19:** Extracted 5 years instead of 2.5 years and failed to recognise the skills heading.
5. **Resume 07:** Could not understand "Seven years" and missed skills mentioned inside a paragraph.

## What I tried but did not work

I tried splitting skills using `/` to handle formats like `PHP / Laravel / MySQL`.

| Approach | Correct skills |
|---|---|
| Before | 18/24 |
| After | 17/24 |

This broke skills like `CI/CD` into two separate skills. It also did not fix resume 24 because its heading, "Skills & Tools", was not recognised.

Since the accuracy decreased, I decided to keep the original approach. Both results can be reproduced using `evaluate.py`.