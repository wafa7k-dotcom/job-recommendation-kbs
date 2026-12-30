# Job Recommendation Knowledge-Based System

A small expert system that matches a person to jobs and **explains why**. It compares the person's major, skills and years of experience with a knowledge base of five jobs. Knowledge-based systems course project (IT424), Qassim University.

## Example

```bash
python recommender.py --major "Computer Science" --skills "Python, Java, Machine Learning" --years 1 --min-score 50
```

```text
1. Junior AI Engineer: 83.33%
   major: match
   skills matched: Python, Machine Learning
   skills missing: TensorFlow
   experience: enough
2. Software Developer: 83.33%
   major: match
   skills matched: Python, Java
   skills missing: Git
   experience: enough
3. Junior Data Analyst: 66.67%
   major: match
   skills matched: Python
   skills missing: SQL, Power BI
   experience: enough
```

## The rules

| Rule | Points |
|---|---|
| IF the major fits the job | 30 |
| Share of the required skills the person has | up to 50 |
| IF the person has the minimum experience | 20 |

Jobs are then ranked by total score. The jobs and their requirements are in `knowledge_base.json`, so they can be changed without touching the code.

## Tests

```bash
pip install pytest
python -m pytest
```

The tests check that the program gives the same scores as the three test cases in the course report.

## Limits

- The jobs and point weights were chosen by the team for learning. They are not real job data.
- The project was inspired by LinkedIn's job recommendations, but it is **not** LinkedIn's algorithm and has no connection to the company.
- A person with no matching major or skills still gets 20 points for a job that needs no experience. Use `--min-score` to hide weak matches.

## Team

Jana Alrayes, Layla Ahmad Aldahami, Wasayif Alsalamah and Wafaa Alluhidan.
Supervised by Dr. Asma Alshargabi.

The team designed the rules and test cases. The Python code in this repository was rewritten later from the course report.
