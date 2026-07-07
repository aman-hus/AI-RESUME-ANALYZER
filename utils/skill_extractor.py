"""
skill_extractor.py

This module extracts skills from resumes and
job descriptions using the predefined skills.csv dataset.
"""
import os

import pandas as pd

from utils.preprocessing import preprocess_text
# ==========================================================
# Project Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SKILLS_CSV = os.path.join(
    BASE_DIR,
    "datasets",      
    "skills.csv"
)

# ==========================================================
# Load Skills Dataset
# ==========================================================

def load_skills():
    """
    Load skills from skills.csv
    """

    skills_df = pd.read_csv(SKILLS_CSV)

    skills = (
        skills_df["Skill"]
        .dropna()
        .astype(str)
        .str.strip()
        .str.lower()
        .unique()
        .tolist()
    )

    return skills


# ==========================================================
# Extract Skills
# ==========================================================

def extract_skills(text):
    """
    Extract skills from any text
    """

    skills = load_skills()

    clean_text = preprocess_text(text)

    extracted = []

    for skill in skills:

        if skill in clean_text:

            extracted.append(skill)

    return sorted(list(set(extracted)))


# ==========================================================
# Resume Skills
# ==========================================================

def extract_resume_skills(resume_text):

    return extract_skills(resume_text)


# ==========================================================
# JD Skills
# ==========================================================

def extract_jd_skills(jd_text):

    return extract_skills(jd_text)

# ==========================================================
# Matching Skills
# ==========================================================

def matching_skills(
    resume_skills,
    jd_skills
):

    return sorted(
        list(
            set(resume_skills)
            &
            set(jd_skills)
        )
    )


# ==========================================================
# Missing Skills
# ==========================================================

def missing_skills(
    resume_skills,
    jd_skills
):

    return sorted(
        list(
            set(jd_skills)
            -
            set(resume_skills)
        )
    )


# ==========================================================
# Additional Skills
# ==========================================================

def additional_skills(
    resume_skills,
    jd_skills
):

    return sorted(
        list(
            set(resume_skills)
            -
            set(jd_skills)
        )
    )


# ==========================================================
# Skill Match Percentage
# ==========================================================

def skill_match_percentage(
    resume_skills,
    jd_skills
):
    """
    Calculate skill match percentage
    """

    if len(jd_skills) == 0:

        return 0.0

    matched = len(
        matching_skills(
            resume_skills,
            jd_skills
        )
    )

    percentage = (
        matched /
        len(jd_skills)
    ) * 100

    return round(percentage, 2)


# ==========================================================
# Complete Skill Analysis
# ==========================================================

def analyze_skills(
    resume_text,
    jd_text
):
    """
    Returns complete skill analysis.
    """

    resume_skills = extract_resume_skills(
    resume_text
)

    jd_skills = extract_jd_skills(
    jd_text
)

    matched = matching_skills(
        resume_skills,
        jd_skills
    )

    missing = missing_skills(
        resume_skills,
        jd_skills
    )

    additional = additional_skills(
        resume_skills,
        jd_skills
    )

    percentage = skill_match_percentage(
        resume_skills,
        jd_skills
    )

    return {

        "resume_skills": resume_skills,

        "jd_skills": jd_skills,

        "matching_skills": matched,

        "missing_skills": missing,

        "additional_skills": additional,

        "skill_match_percentage": percentage

    }