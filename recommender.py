"""A small knowledge-based job recommender with explainable IF-THEN rules."""

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

KNOWLEDGE_BASE = Path(__file__).with_name("knowledge_base.json")
MAJOR_POINTS = 30
SKILL_POINTS = 50
EXPERIENCE_POINTS = 20


@dataclass
class Match:
    title: str
    score: float
    major_match: bool
    matched_skills: list
    missing_skills: list
    experience_match: bool


def load_jobs(path=KNOWLEDGE_BASE):
    return json.loads(Path(path).read_text("utf-8"))


def normalise(text):
    return " ".join(text.lower().split())


def evaluate(job, major, skills, years):
    """Apply the three rules to one job and keep the reasons."""
    owned = {normalise(s) for s in skills}
    matched = [s for s in job["skills"] if normalise(s) in owned]
    missing = [s for s in job["skills"] if normalise(s) not in owned]
    major_match = normalise(major) in {normalise(m) for m in job["majors"]}
    experience_match = years >= job["min_years"]

    score = 0.0
    if major_match:
        score += MAJOR_POINTS
    score += SKILL_POINTS * len(matched) / len(job["skills"])
    if experience_match:
        score += EXPERIENCE_POINTS
    return Match(job["title"], round(score, 2), major_match, matched, missing, experience_match)


def recommend(major, skills, years, min_score=0, jobs=None):
    """Rank jobs from best to worst. Jobs with equal scores keep their stored order."""
    if years < 0:
        raise ValueError("years must be zero or more")
    matches = [evaluate(job, major, skills, years) for job in (jobs or load_jobs())]
    kept = [m for m in matches if m.score >= min_score]
    return sorted(kept, key=lambda m: m.score, reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--major", required=True)
    parser.add_argument("--skills", required=True, help="comma-separated list")
    parser.add_argument("--years", type=int, default=0)
    parser.add_argument("--min-score", type=float, default=0)
    args = parser.parse_args()

    skills = [s for s in args.skills.split(",") if s.strip()]
    matches = recommend(args.major, skills, args.years, args.min_score)
    if not matches:
        print("No job reaches the minimum score.")
    for rank, m in enumerate(matches, 1):
        print(f"{rank}. {m.title}: {m.score:g}%")
        print(f"   major: {'match' if m.major_match else 'no match'}")
        print(f"   skills matched: {', '.join(m.matched_skills) or 'none'}")
        print(f"   skills missing: {', '.join(m.missing_skills) or 'none'}")
        print(f"   experience: {'enough' if m.experience_match else 'not enough'}")


if __name__ == "__main__":
    main()
