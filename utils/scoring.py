"""
scoring.py

Calculates Resume Score based on:
1. JD Match
2. Skill Match
3. Projects
4. Education
5. Certifications
6. Resume Completeness

Returns:
- Resume Score
- Grade
- Detailed Breakdown
"""


# ==========================================================
# Grade
# ==========================================================

def get_grade(score):

    if score >= 90:
        return "Excellent"

    elif score >= 75:
        return "Very Good"

    elif score >= 60:
        return "Good"

    elif score >= 40:
        return "Average"

    else:
        return "Needs Improvement"


# ==========================================================
# Resume Score
# ==========================================================

def calculate_resume_score(

    jd_match,

    skill_match,

    projects=0,

    education=True,

    certifications=0,

    github=False,

    linkedin=False,

    phone=False,

    email=False

):

    breakdown = {}

    # -----------------------------------
    # JD Match (40 Marks)
    # -----------------------------------

    jd_score = min((jd_match / 100) * 40, 40)

    breakdown["JD Match"] = round(jd_score,2)

    # -----------------------------------
    # Skill Match (25 Marks)
    # -----------------------------------

    skill_score = min((skill_match / 100) * 25,25)

    breakdown["Skill Match"] = round(skill_score,2)

    # -----------------------------------
    # Projects (10 Marks)
    # -----------------------------------

    if projects >= 3:
        project_score = 10

    elif projects == 2:
        project_score = 7

    elif projects == 1:
        project_score = 4

    else:
        project_score = 0

    breakdown["Projects"] = project_score

    # -----------------------------------
    # Education (5 Marks)
    # -----------------------------------

    education_score = 5 if education else 0

    breakdown["Education"] = education_score

    # -----------------------------------
    # Certifications (5 Marks)
    # -----------------------------------

    if certifications >= 3:
        cert_score = 5

    elif certifications == 2:
        cert_score = 4

    elif certifications == 1:
        cert_score = 2

    else:
        cert_score = 0

    breakdown["Certifications"] = cert_score

    # -----------------------------------
    # Resume Completeness (15 Marks)
    # -----------------------------------

    profile_score = 0

    if github:
        profile_score += 5

    if linkedin:
        profile_score += 4

    if phone:
        profile_score += 3

    if email:
        profile_score += 3

    breakdown["Profile"] = profile_score

    # -----------------------------------
    # Total Score
    # -----------------------------------

    total_score = round(sum(breakdown.values()),2)

    total_score = min(total_score,100)

    grade = get_grade(total_score)

    return {

        "resume_score": total_score,

        "grade": grade,

        "breakdown": breakdown

    }