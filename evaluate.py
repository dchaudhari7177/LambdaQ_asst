"""Run the extractor on every resume and print how often each field is right.

Usage: python evaluate.py
"""
import json
import sys

from extract import extract, get_skills

FIELDS = ["name", "email", "years", "skills"]


def is_correct(field, got, want):
    if field == "years":
        return abs(got - want) <= 0.5
    if field == "skills":   # every skill found, nothing extra, any order
        return sorted(s.lower() for s in got) == sorted(s.lower() for s in want)
    return got.lower() == want.lower()


def run():
    """Return {resume id: {field: (is it correct, got, want)}}."""
    with open("answers.json", encoding="utf-8") as file:
        answers = json.load(file)
    results = {}
    for id, want in answers.items():
        with open(f"resumes/{id}.txt", encoding="utf-8") as file:
            got = extract(file.read())
        results[id] = {f: (is_correct(f, got[f], want[f]), got[f], want[f]) for f in FIELDS}
    return results


def print_accuracy(title, results):
    print(f"\n{title} ({len(results)} resumes)")
    for field in FIELDS:
        right = sum(result[field][0] for result in results.values())
        print(f"  {field:7} {right}/{len(results)} = {right / len(results):.0%}")


def print_failed_change():
    """The change that did not help: also split skills on '/'."""
    before = after = 0
    with open("answers.json", encoding="utf-8") as file:
        answers = json.load(file)
    for id, want in answers.items():
        with open(f"resumes/{id}.txt", encoding="utf-8") as file:
            text = file.read()
        before += is_correct("skills", get_skills(text), want["skills"])
        after += is_correct("skills", get_skills(text, ",|;/"), want["skills"])
    print("\nChange that did not help: also split skills on '/'")
    print(f"  skills before {before}/{len(answers)}, after {after}/{len(answers)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")   # Windows cannot print "●" otherwise
    results = run()
    # I looked at 01-12 while writing the rules. 13-24 were kept for the final check.
    print_accuracy("Practice", {id: r for id, r in results.items() if id <= "12"})
    print_accuracy("Final check", {id: r for id, r in results.items() if id > "12"})
    print_accuracy("All", results)

    print("\nFailures")
    for id, result in results.items():
        for field in FIELDS:
            correct, got, want = result[field]
            if not correct:
                print(f"  {id} {field}: got {got!r}, want {want!r}")

    print_failed_change()
