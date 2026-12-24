# Resume field extractor

Reads a plain-text resume and prints JSON with name, email, years of experience and skills.
It needs Python 3.8 or newer and nothing else.

## Commands

Run these from inside this folder.

```
python extract.py resumes/01.txt    # extract one resume
python evaluate.py                  # reproduce every number below
python test_extract.py              # run the tests
```

## Approach

Simple rules: a few regular expressions and a list of section headings. I chose rules because
24 resumes are too few to train a model, an API costs money and can change its answers, and with
rules I can point to the exact line that caused a mistake.

## Evaluation set

- 24 made-up resumes in `resumes/`. No real people.
- They were written before the extractor. Some are clean, and some are awkward on purpose: two emails,
  overlapping jobs, no skills heading, unusual dates.
- The correct answers are in `answers.json`. They were not produced by the extractor.
- 01-12 are for practice: I looked at their mistakes while writing the rules.
- 13-24 are for the final check: I did not change any rule because of them.

How an answer is decided:

- **Years**: time in jobs and internships. Overlapping jobs count once. "Present" means December 2026,
  and a year on its own means January. With no job dates, use the number the resume states.
- **Skills**: what the skills section lists. With no such section, the tools the person says they use.

How an answer is scored:

- **Name, email**: must match, ignoring capital letters.
- **Years**: within 0.5.
- **Skills**: the whole list must match. One missing or extra skill makes it wrong.

## Results

| Field  | Practice (01-12) | Final check (13-24) | All 24 |
|--------|------------------|---------------------|--------|
| Name   | 11/12 = 92%  | 10/12 = 83%  | 21/24 = 88% |
| Email  | 10/12 = 83%  | 12/12 = 100% | 22/24 = 92% |
| Years  | 10/12 = 83%  | 7/12 = 58%   | 17/24 = 71% |
| Skills | 11/12 = 92%  | 7/12 = 58%   | 18/24 = 75% |

The final check is the fairer number. Years and skills drop a lot there, because those rules only
know the formats I had already seen.

## 5 worst failures

A wrong answer costs 2 points and a blank or zero answer costs 1, because a wrong answer looks
believable. Ties go to the lower resume number.

1. **Resume 11, name and email.** A recruitment agency put its own lines at the top. The code takes the
   first line as the name and the first email it finds, so it returned the agency's details.
2. **Resume 18, name and skills.** The name and email share one line. The code skips any line with an
   email, so it moved on and returned the heading "Employment". It also does not split on "and", so
   "QuickBooks and Tally" became one skill.
3. **Resume 17, years and skills.** "Employment History" and "till date" are not known, so years is 0.
   "Languages" is not a known heading either, so Tamil, English and Hindi became skills.
4. **Resume 19, years and skills.** The pattern only reads whole numbers, so "2.5 years" became 5.
   The skills heading is "What I work with", which is not in the list, so skills is empty.
5. **Resume 07, years and skills.** "Seven years" is a word, not a digit. The skills are inside a
   paragraph with no heading, so nothing was found.

## A change that did not help

Resume 24 writes skills as "PHP / Laravel / MySQL", so I tried splitting skills on `/` as well.

| | Skills correct |
|---|---|
| Before | 18/24 |
| After  | 17/24 |

It broke "CI/CD" in resume 06 into "CI" and "CD". It did not even fix resume 24, because the heading
there, "Skills & Tools", is not recognised. I left it off. `evaluate.py` prints both numbers.
