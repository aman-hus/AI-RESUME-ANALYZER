"""
predict.py

End-to-End Resume Analysis Pipeline
"""

import joblib
import numpy as np

from tensorflow.keras.models import load_model

import sys
import os



# PROJECT_ROOT = os.path.abspath("..")
# sys.path.insert(0, PROJECT_ROOT)

# print(PROJECT_ROOT)
# -----------------------------
# Import Utility Modules
# -----------------------------

from utils.parser import parse_resume
from utils.preprocessing import preprocess_text
from utils.skill_extractor import extract_skills
from utils.similarity import calculate_similarity,analyze_similarity
from utils.scoring import calculate_resume_score
from utils.suggestions import generate_suggestions

# -----------------------------
# Model Paths
# -----------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "models")

BEST_MODEL_PATH = os.path.join(MODEL_DIR, "best_model.pkl")
TFIDF_PATH = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")
LABEL_ENCODER_PATH = os.path.join(MODEL_DIR, "label_encoder.pkl")

LSTM_MODEL_PATH = os.path.join(MODEL_DIR, "lstm_model.keras")
GRU_MODEL_PATH = os.path.join(MODEL_DIR, "gru_model.keras")

TOKENIZER_PATH = os.path.join(MODEL_DIR, "tokenizer.pkl")

SIMILARITY_PATH = os.path.join(
    MODEL_DIR,
    "similarity_vectorizer.pkl"
)

# -----------------------------
# Load Models
# -----------------------------

print("Loading Models...")

classifier = joblib.load(BEST_MODEL_PATH)

tfidf_vectorizer = joblib.load(TFIDF_PATH)

label_encoder = joblib.load(LABEL_ENCODER_PATH)

tokenizer = joblib.load(TOKENIZER_PATH)

lstm_model = load_model(LSTM_MODEL_PATH)

gru_model = load_model(GRU_MODEL_PATH)

similarity_vectorizer = joblib.load(
    SIMILARITY_PATH
)

print("All Models Loaded Successfully")


# ==========================================================
# Resume Parsing & Preprocessing
# ==========================================================

def prepare_resume(resume_path):
    """
    Parse the resume PDF and preprocess its text.

    Parameters
    ----------
    resume_path : str
        Path to the resume PDF.

    Returns
    -------
    dict
        Parsed resume information and cleaned text.
    """

    print("\nParsing Resume...")

    resume_data = parse_resume(resume_path)

    print("Resume Parsed Successfully.")

    # Extract raw resume text
    resume_text = resume_data.get("text", "")

    # Preprocess the text
    clean_text = preprocess_text(resume_text)

    # Save cleaned text back into dictionary
    resume_data["clean_text"] = clean_text

    return resume_data


# ==========================================================
# Predict Resume Category
# ==========================================================

def predict_resume_category(clean_text):
    """
    Predict the resume category using the trained ML model.
    """

    vector = tfidf_vectorizer.transform([clean_text])

    prediction = classifier.predict(vector)[0]

    category = label_encoder.inverse_transform([prediction])[0]

    return category


# ==========================================================
# Skill Matching
# ==========================================================

def calculate_skill_match(resume_skills, jd_skills):

    resume_set = set(skill.lower() for skill in resume_skills)
    jd_set = set(skill.lower() for skill in jd_skills)

    matching = sorted(list(resume_set & jd_set))
    missing = sorted(list(jd_set - resume_set))

    if len(jd_set) == 0:
        percentage = 0
    else:
        percentage = round((len(matching) / len(jd_set)) * 100, 2)

    return {
        "matching_skills": matching,
        "missing_skills": missing,
        "skill_match_percentage": percentage
    }


def analyze_resume(resume_path, job_description):

    # -----------------------------------
    # Parse Resume
    # -----------------------------------

    resume = prepare_resume(resume_path)

    clean_text = resume["clean_text"]

    resume_text = resume["text"]

    # -----------------------------------
    # Predict Category
    # -----------------------------------

    category = predict_resume_category(clean_text)

    # -----------------------------------
    # Resume Skills
    # -----------------------------------

    resume_skills = resume["skills"]

    # -----------------------------------
    # JD Skills
    # -----------------------------------

    jd_skills = extract_skills(job_description)

    skill_result = calculate_skill_match(
        resume_skills,
        jd_skills
    )

    # -----------------------------------
    # Similarity
    # -----------------------------------

    similarity_result = analyze_similarity(
        resume_text,
        job_description
    )

    # -----------------------------------
    # Resume Score
    # -----------------------------------

    score_result = calculate_resume_score(

    jd_match=similarity_result["similarity_percentage"],

    skill_match=skill_result["skill_match_percentage"],

    projects=len(resume["projects"]),

    education=len(resume["education"]) > 0,

    certifications=0,   # Update later when certification parser is ready

    github=resume["github"] is not None,

    linkedin=resume["linkedin"] is not None,

    phone=resume["phone"] is not None,

    email=resume["email"] is not None

)


    # -----------------------------------
    # Suggestions
    # -----------------------------------

    suggestion_result = generate_suggestions(

    resume_score=score_result["resume_score"],

    jd_match=similarity_result["similarity_percentage"],

    missing_skills=skill_result["missing_skills"],

    github=resume["github"] is not None,

    linkedin=resume["linkedin"] is not None,

    projects=len(resume["projects"]),

    certifications=0,   # Update later after adding certification parser

    education=len(resume["education"]) > 0,

    phone=resume["phone"] is not None,

    email=resume["email"] is not None

)

    # -----------------------------------
    # Final Dictionary
    # -----------------------------------

    result = {

        "candidate_name": resume["name"],

        "email": resume["email"],

        "phone": resume["phone"],

        "category": category,

        "resume_score": score_result,

        "similarity": similarity_result,

        "resume_skills": resume_skills,

        **skill_result,

        "suggestions": suggestion_result

    }

    return result


if __name__ == "__main__":
    resume_path = os.path.join(
    BASE_DIR,
    "datasets",
    "RESUMEFINAL.pdf"
    )
    job_description = """
    We are looking for an AI Engineer.

    Responsibilities:
    Develop Machine Learning models.
    Deploy ML pipelines.
    Work on NLP applications.
    Build REST APIs.

    Required Skills:
    Python
    Machine Learning
    Deep Learning
    TensorFlow
    SQL
    Git
    Docker
    AWS
    Scikit-learn
    Pandas
    NumPy
    """
    result = analyze_resume(
    resume_path,
    job_description
    )

    print("\n==============================")
    print("AI RESUME ANALYZER")
    print("==============================")

    for key, value in result.items():
        print(f"\n{key.upper()}")

        print(value)