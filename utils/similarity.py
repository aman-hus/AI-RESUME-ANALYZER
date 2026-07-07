"""
similarity.py

This module calculates similarity between
Resume and Job Description using TF-IDF
and Cosine Similarity.
"""

import re
import numpy as np
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from utils.preprocessing import preprocess_text




# ==========================================================
# Clean Text
# ==========================================================

def clean_text(text):
    """
    Extra cleaning before similarity calculation.
    """

    if not isinstance(text, str):
        text = str(text)

    text = preprocess_text(text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================================
# TF-IDF Similarity
# ==========================================================

def calculate_similarity(resume_text, jd_text):
    """
    Returns cosine similarity percentage.
    """

    resume_text = clean_text(resume_text)
    jd_text = clean_text(jd_text)

    documents = [resume_text, jd_text]

    # vectorizer = TfidfVectorizer()

    # tfidf_matrix = vectorizer.fit_transform(documents)

    # import joblib

    vectorizer = joblib.load("models/similarity_vectorizer.pkl")

    tfidf = vectorizer.transform([resume_text, jd_text])

    similarity = cosine_similarity(
        tfidf[0:1],
        tfidf[1:2]
    )[0][0]

    similarity_percentage = round(similarity * 100, 2)

    return similarity_percentage


# ==========================================================
# Feature Importance
# ==========================================================

def top_common_keywords(resume_text, jd_text, top_n=20):
    """
    Returns important common keywords
    between Resume and JD.
    """

    resume_text = clean_text(resume_text)
    jd_text = clean_text(jd_text)

    vectorizer = TfidfVectorizer()

    tfidf = vectorizer.fit_transform(
        [resume_text, jd_text]
    )

    features = vectorizer.get_feature_names_out()

    resume_vector = tfidf.toarray()[0]
    jd_vector = tfidf.toarray()[1]

    common = np.minimum(
        resume_vector,
        jd_vector
    )

    indices = np.argsort(common)[::-1]

    keywords = []

    for idx in indices:

        if common[idx] > 0:

            keywords.append(

                (
                    features[idx],
                    round(common[idx],4)
                )

            )

    return keywords[:top_n]


# ==========================================================
# Complete Analysis
# ==========================================================

def analyze_similarity(
    resume_text,
    jd_text
):

    similarity = calculate_similarity(
        resume_text,
        jd_text
    )

    keywords = top_common_keywords(
        resume_text,
        jd_text
    )

    return {

        "similarity_percentage": similarity,

        "top_common_keywords": keywords

    }