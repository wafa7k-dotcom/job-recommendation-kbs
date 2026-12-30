import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))
from recommender import recommend  # noqa: E402

# Results published in the project report (Tables 7.1 to 7.3).
REPORT = [
    (
        ("Information Technology", ["Python", "SQL", "Power BI"], 0),
        [
            ("Junior Data Analyst", 100),
            ("Business Intelligence Analyst", 83.33),
            ("Cybersecurity Analyst", 50),
            ("Junior AI Engineer", 46.67),
            ("Software Developer", 46.67),
        ],
    ),
    (
        ("Cybersecurity", ["Networking", "Linux", "Security"], 1),
        [
            ("Cybersecurity Analyst", 100),
            ("Junior Data Analyst", 20),
            ("Business Intelligence Analyst", 20),
            ("Junior AI Engineer", 20),
            ("Software Developer", 20),
        ],
    ),
    (
        ("Computer Science", ["Python", "Java", "Machine Learning"], 1),
        [
            ("Junior AI Engineer", 83.33),
            ("Software Developer", 83.33),
            ("Junior Data Analyst", 66.67),
            ("Business Intelligence Analyst", 20),
            ("Cybersecurity Analyst", 20),
        ],
    ),
]


@pytest.mark.parametrize("profile, expected", REPORT)
def test_matches_report_tables(profile, expected):
    assert [(m.title, m.score) for m in recommend(*profile)] == expected


def test_minimum_score_removes_weak_matches():
    matches = recommend("Cybersecurity", ["Networking", "Linux", "Security"], 1, min_score=50)
    assert [m.title for m in matches] == ["Cybersecurity Analyst"]


def test_input_is_case_and_space_insensitive():
    assert recommend(" information  technology", ["python ", "sql", "POWER BI"], 0)[0].score == 100


def test_no_skills_and_negative_years():
    assert recommend("Art", [], 0)[0].score == 20
    with pytest.raises(ValueError):
        recommend("Art", [], -1)
