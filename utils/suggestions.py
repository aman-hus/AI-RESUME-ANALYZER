"""
suggestions.py

Generate intelligent suggestions based on:

✓ JD Match
✓ Missing Skills
✓ Resume Score
✓ Resume Details

"""


def generate_suggestions(

        resume_score,

        jd_match,

        missing_skills,

        github,

        linkedin,

        projects,

        certifications,

        education,

        phone,

        email

):

    suggestions = []

    # ------------------------------------------
    # Resume Score
    # ------------------------------------------

    if resume_score < 60:

        suggestions.append(
            "Overall resume quality is low. Improve projects, skills and formatting."
        )

    elif resume_score < 80:

        suggestions.append(
            "Resume is good but can be improved for better ATS performance."
        )

    # ------------------------------------------
    # JD Match
    # ------------------------------------------

    if jd_match < 60:

        suggestions.append(
            "Your resume has a low match with the selected Job Description."
        )

    elif jd_match < 80:

        suggestions.append(
            "Improve your resume according to the Job Description."
        )

    # ------------------------------------------
    # Missing Skills
    # ------------------------------------------

    if len(missing_skills) > 0:

        suggestions.append(

            "Learn or add these skills: "

            + ", ".join(missing_skills)

        )

    # ------------------------------------------
    # GitHub
    # ------------------------------------------

    if not github:

        suggestions.append(

            "Add your GitHub profile."

        )

    # ------------------------------------------
    # LinkedIn
    # ------------------------------------------

    if not linkedin:

        suggestions.append(

            "Add your LinkedIn profile."

        )

    # ------------------------------------------
    # Email
    # ------------------------------------------

    if not email:

        suggestions.append(

            "Add a professional email address."

        )

    # ------------------------------------------
    # Phone
    # ------------------------------------------

    if not phone:

        suggestions.append(

            "Add your phone number."

        )

    # ------------------------------------------
    # Education
    # ------------------------------------------

    if not education:

        suggestions.append(

            "Include your education details."

        )

    # ------------------------------------------
    # Projects
    # ------------------------------------------

    if projects < 3:

        suggestions.append(

            "Add at least 3 strong projects."

        )

    # ------------------------------------------
    # Certifications
    # ------------------------------------------

    if certifications < 2:

        suggestions.append(

            "Include relevant certifications."

        )

    # ------------------------------------------
    # Perfect Resume
    # ------------------------------------------

    if len(suggestions) == 0:

        suggestions.append(

            "Excellent Resume! Keep it updated."

        )

    return suggestions