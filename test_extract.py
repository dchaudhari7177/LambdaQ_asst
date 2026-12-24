"""Usage: python test_extract.py"""
import unittest

from evaluate import is_correct
from extract import extract, get_email, get_name, get_skills, get_years


class TestExtract(unittest.TestCase):

    def test_whole_resume(self):
        text = ("Asha Verma\nasha@example.com\n\nExperience\nTester, Acme\n"
                "Jan 2020 - Jan 2022\n\nSkills\nPython, SQL\n")
        self.assertEqual(extract(text), {
            "name": "Asha Verma", "email": "asha@example.com",
            "years": 2.0, "skills": ["Python", "SQL"]})

    def test_name_skips_title_and_contact_lines(self):
        text = "RESUME\nasha@example.com\n+91 98450\nData Analyst\nAsha Verma"
        self.assertEqual(get_name(text), "Asha Verma")

    def test_email_missing(self):
        self.assertEqual(get_email("Asha Verma"), "")

    def test_overlapping_jobs_count_once(self):
        text = "Experience\nJan 2020 - Jan 2022\n01/2021 - 01/2023"
        self.assertEqual(get_years(text), 3.0)

    def test_present_is_december_2026(self):
        self.assertEqual(get_years("Experience\nDec 2024 - Present"), 2.0)

    def test_education_dates_are_not_work(self):
        self.assertEqual(get_years("Education\n2018 - 2022"), 0.0)

    def test_job_dates_beat_the_sentence(self):
        text = "Experience\nJan 2020 - Jan 2023\nA company with 20 years of experience"
        self.assertEqual(get_years(text), 3.0)

    def test_sentence_is_used_without_dates(self):
        self.assertEqual(get_years("Tester with 5+ years of experience"), 5.0)

    def test_skills_groups_levels_and_slash(self):
        text = "Skills\nLanguages: Python (advanced), Java\n- CI/CD\n\nHobbies\nChess"
        self.assertEqual(get_skills(text), ["Python", "Java", "CI/CD"])

    def test_scoring(self):
        self.assertTrue(is_correct("skills", ["sql", "Python"], ["Python", "SQL"]))
        self.assertFalse(is_correct("skills", ["Python"], ["Python", "SQL"]))
        self.assertTrue(is_correct("years", 3.4, 3))
        self.assertFalse(is_correct("years", 3.6, 3))


if __name__ == "__main__":
    unittest.main()
