import re
import pdfplumber
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SKILLS_CSV = os.path.join(
    BASE_DIR,
    "datasets",      # change to "datasets" if that's your folder name
    "skills.csv"
)


# ==============================
# Extract Text from PDF
# ==============================
def extract_text_from_pdf(pdf_path):
    """
    Extract text from uploaded PDF resume.
    """

    text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# ==============================
# Extract Email
# ==============================
def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


# ==============================
# Extract Phone
# ==============================
def extract_phone(text):

    pattern = r'(\+91[-\s]?)?[6-9]\d{9}'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


# ==============================
# Extract LinkedIn
# ==============================
def extract_linkedin(text):

    pattern = r'https?://(www\.)?linkedin\.com/in/[A-Za-z0-9_-]+'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


# ==============================
# Extract GitHub
# ==============================
def extract_github(text):

    pattern = r'https?://(www\.)?github\.com/[A-Za-z0-9_-]+'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


# ==============================
# Extract Name
# ==============================
def extract_name(text):
    """
    Assumes first non-empty line is candidate name.
    """

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line.split()) <= 4:

            if not any(char.isdigit() for char in line):

                return line

    return None


# ==============================
# Extract Skills
# ==============================
def extract_skills(text):

    skills_df = pd.read_csv(SKILLS_CSV)

    skill_list = skills_df["Skill"].dropna().tolist()

    found_skills = []

    text_lower = text.lower()

    for skill in skill_list:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return sorted(list(set(found_skills)))


# ==============================
# Extract Education
# ==============================
def extract_education(text):

    education_keywords = [

        "B.Tech",
        "M.Tech",
        "Bachelor",
        "Master",
        "BCA",
        "MCA",
        "B.Sc",
        "M.Sc",
        "MBA",
        "PhD",
        "Diploma"

    ]

    found = []

    for edu in education_keywords:

        if edu.lower() in text.lower():

            found.append(edu)

    return found


# ==============================
# Extract Experience
# ==============================
def extract_experience(text):

    pattern = r'(\d+)\+?\s*(years|year|yrs|yr)'

    matches = re.findall(pattern, text.lower())

    if matches:

        return matches

    if "fresher" in text.lower():

        return "Fresher"

    return None


# ==============================
# Extract Projects
# ==============================
def extract_projects(text):

    project_keywords = [

        "project",

        "projects",

        "academic project",

        "personal project"

    ]

    found = []

    lines = text.split("\n")

    capture = False

    for line in lines:

        lower = line.lower()

        if any(keyword in lower for keyword in project_keywords):

            capture = True
            continue

        if capture:

            if line.strip() == "":

                break

            found.append(line.strip())

    return found


# ==============================
# Main Parser
# ==============================
def parse_resume(pdf_path):

    text = extract_text_from_pdf(pdf_path)

    data = {

        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "linkedin": extract_linkedin(text),

        "github": extract_github(text),

        "education": extract_education(text),

        "experience": extract_experience(text),

        "skills": extract_skills(text),

        "projects": extract_projects(text),

        "text": text

    }

    return data