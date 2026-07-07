"""
preprocessing.py

This module provides reusable text preprocessing functions
for the AI Resume Analyzer project.
"""

import re
import string
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

import nltk

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("tokenizers/punkt_tab")
except LookupError:
    nltk.download("punkt_tab")

try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")

try:
    nltk.data.find("corpora/wordnet")
except LookupError:
    nltk.download("wordnet")

try:
    nltk.data.find("corpora/omw-1.4")
except LookupError:
    nltk.download("omw-1.4")

# ----------------------------------------------------
# Download NLTK resources (only first time)
# ----------------------------------------------------
try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")

try:
    nltk.data.find("corpora/wordnet")
except LookupError:
    nltk.download("wordnet")

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("corpora/omw-1.4")
except LookupError:
    nltk.download("omw-1.4")


# ----------------------------------------------------
# Initialize
# ----------------------------------------------------
STOP_WORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()


# ----------------------------------------------------
# Lowercase
# ----------------------------------------------------
def to_lowercase(text):
    return text.lower()


# ----------------------------------------------------
# Remove URLs
# ----------------------------------------------------
def remove_urls(text):
    return re.sub(r"http\S+|www\S+|https\S+", "", text)


# ----------------------------------------------------
# Remove Email
# ----------------------------------------------------
def remove_emails(text):
    return re.sub(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        "",
        text
    )


# ----------------------------------------------------
# Remove Phone Number
# ----------------------------------------------------
def remove_phone_numbers(text):
    return re.sub(
        r"(\+?\d{1,3}[-.\s]?)?(\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}",
        "",
        text
    )


# ----------------------------------------------------
# Remove LinkedIn URLs
# ----------------------------------------------------
def remove_linkedin(text):
    return re.sub(
        r"https?://(www\.)?linkedin\.com/\S+",
        "",
        text
    )


# ----------------------------------------------------
# Remove GitHub URLs
# ----------------------------------------------------
def remove_github(text):
    return re.sub(
        r"https?://(www\.)?github\.com/\S+",
        "",
        text
    )


# ----------------------------------------------------
# Remove Punctuation
# ----------------------------------------------------
def remove_punctuation(text):
    return text.translate(
        str.maketrans("", "", string.punctuation)
    )


# ----------------------------------------------------
# Remove Numbers
# ----------------------------------------------------
def remove_numbers(text):
    return re.sub(r"\d+", "", text)


# ----------------------------------------------------
# Remove Extra Spaces
# ----------------------------------------------------
def remove_extra_spaces(text):
    return " ".join(text.split())


# ----------------------------------------------------
# Tokenization
# ----------------------------------------------------
def tokenize(text):
    return nltk.word_tokenize(text)


# ----------------------------------------------------
# Remove Stopwords
# ----------------------------------------------------
def remove_stopwords(tokens):
    return [
        word
        for word in tokens
        if word not in STOP_WORDS
    ]


# ----------------------------------------------------
# Lemmatization
# ----------------------------------------------------
def lemmatize(tokens):

    return [
        LEMMATIZER.lemmatize(word)
        for word in tokens
    ]


# ----------------------------------------------------
# Join Tokens
# ----------------------------------------------------
def join_tokens(tokens):
    return " ".join(tokens)


# ----------------------------------------------------
# Complete Pipeline
# ----------------------------------------------------
def preprocess_text(text):
    """
    Complete preprocessing pipeline.
    """

    text = to_lowercase(text)

    text = remove_urls(text)

    text = remove_emails(text)

    text = remove_phone_numbers(text)

    text = remove_linkedin(text)

    text = remove_github(text)

    text = remove_punctuation(text)

    text = remove_numbers(text)

    text = remove_extra_spaces(text)

    tokens = tokenize(text)

    tokens = remove_stopwords(tokens)

    tokens = lemmatize(tokens)

    clean_text = join_tokens(tokens)

    return clean_text