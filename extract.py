"""Read a plain-text resume and print name, email, years and skills as JSON.

Usage: python extract.py resumes/01.txt
"""
import json
import re
import sys

# "Present" means this month. It is fixed so the results never change.
TODAY = "Dec 2026"

MONTHS = ["jan", "feb", "mar", "apr", "may", "jun",
          "jul", "aug", "sep", "oct", "nov", "dec"]

SKILL_HEADINGS = ["skills", "technical skills", "key skills"]
JOB_HEADINGS = ["experience", "work experience", "employment", "internship"]
OTHER_HEADINGS = ["summary", "profile", "objective", "education", "projects",
                  "certifications", "awards", "publications", "hobbies"]
JOB_TITLES = ["engineer", "developer", "analyst", "manager"]
ALL_HEADINGS = SKILL_HEADINGS + JOB_HEADINGS + OTHER_HEADINGS


def get_section(text, headings):
    """Return the lines that sit under any of the given headings."""
    lines = []
    inside = False
    for line in text.splitlines():
        heading, _, rest = line.partition(":")
        heading = heading.strip().lower()
        if heading in headings:
            inside = True
            lines.append(rest)
        elif heading in ALL_HEADINGS:
            inside = False
        elif inside:
            lines.append(line)
    return lines


def get_email(text):
    match = re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", text)
    return match.group().lower() if match else ""


def get_name(text):
    """The name is the first line that is not a title, email or phone number."""
    for line in text.splitlines():
        line = line.replace("Name:", "").split("|")[0].strip()
        if not line or line.lower() in ["resume", "curriculum vitae"]:
            continue
        if "@" in line or re.search(r"\d", line):
            continue
        if line.split()[-1].lower() in JOB_TITLES:
            continue
        return line.title()
    return ""


def to_months(text):
    """Turn 'Mar 2021', '03/2021' or '2021' into a count of months."""
    if text.lower() == "present":
        text = TODAY
    year = int(re.search(r"\d{4}", text).group())
    month = 1
    if "/" in text:
        month = int(text.split("/")[0])
    elif text[:3].lower() in MONTHS:
        month = MONTHS.index(text[:3].lower()) + 1
    return year * 12 + month


def get_years(text):
    """Add up the job dates. If there are none, use 'N years' from the text."""
    a_date = r"((?:[A-Za-z]+ |\d\d/)?\d{4}"
    pattern = a_date + r")\s*[-–]\s*" + a_date + r"|Present)"
    months = set()   # a set, so two jobs in the same month count once
    for start, end in re.findall(pattern, "\n".join(get_section(text, JOB_HEADINGS))):
        months.update(range(to_months(start), to_months(end)))
    if months:
        return round(len(months) / 12, 1)

    match = re.search(r"(\d+)\+? years", text)
    return float(match.group(1)) if match else 0.0


def get_skills(text, separators=",|;"):
    skills = []
    for line in get_section(text, SKILL_HEADINGS):
        line = re.sub(r"\(.*?\)", "", line)   # "Python (advanced)" -> "Python"
        line = line.split(":")[-1]            # "Tools: Excel" -> "Excel"
        for skill in re.split(f"[{separators}]", line):
            skill = skill.strip(" -•\t")
            if skill:
                skills.append(skill)
    return skills


def extract(text):
    return {
        "name": get_name(text),
        "email": get_email(text),
        "years": get_years(text),
        "skills": get_skills(text),
    }


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    with open(sys.argv[1], encoding="utf-8") as file:
        print(json.dumps(extract(file.read()), indent=2, ensure_ascii=False))
