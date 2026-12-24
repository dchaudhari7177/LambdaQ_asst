# Notes

## How I approached it

1. Wrote the 24 resumes and their answers first.
2. Wrote the simplest extractor that could work, then `evaluate.py`.
3. Fixed mistakes on resumes 01-12 only, one per commit, and ran the evaluation after each.
4. Ran the final check on 13-24 and left those failures as they are.

## Two decisions

**1. Job dates come before the sentence "N years of experience".**
My first version did the opposite. Resume 10 says "a company with 20 years of experience", and the code
gave the person 20 years. Dates fixed that. I rejected keeping the sentence first.

**2. Skills come only from the skills section.**
I rejected searching the whole resume for a list of known skills. In a quick trial with about 45 skills
it got 19/24 instead of 18/24, so it was slightly better on score. But it gave resume 07 "Hadoop", which
the person says they have not used, and resume 10 "Swift", which came from the company name "Swift
Freight". I prefer a missing skill to an invented one. That trial is not in the repo.

## What is wrong or unfinished

- A career break with dates counts as work. Resume 20 gets 8.9 years instead of 6, because the code adds
  every date range in the experience section without reading the line above it.
- Headings must match the list in `extract.py` exactly. "Employment History" and "Skills & Tools" are
  missed, and then the whole section is lost.
- `line.title()` damages some names: "McDonald" becomes "Mcdonald". The score ignores capitals, so the
  evaluation does not show this.
- The resumes were written by the same side that wrote the rules, so real resumes would score lower.
  13-24 were not used for fixes, but their content was known, so it is not a blind test.

## With another day

1. Match headings loosely, for example any short line containing "skill" or "employment".
2. Read more date styles: "2021-07 to 2024-07", "till date", "since January 2021".
3. Skip date ranges under "career break".
4. Write 12 new resumes, ideally by someone else, for a new final check.

## AI help

I used Claude (an AI assistant) to draft the code, the resumes, the answers and these notes.
