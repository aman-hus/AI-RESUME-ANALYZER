import os
import tempfile
import streamlit as st
import plotly.graph_objects as go

import plotly.express as px

from predict import analyze_resume

# ===================================
# Load CSS
# ===================================

def load_css():

    with open("styles.css") as f:

        st.markdown(

            f"<style>{f.read()}</style>",

            unsafe_allow_html=True

        )

# ==========================================================
# Streamlit Page Config
# ==========================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

load_css()

# ==========================================================
# Title
# ==========================================================

st.title("🤖 AI Resume Analyzer")

st.markdown(
    """
Upload your resume and paste a Job Description.
The application will analyze your resume using
Machine Learning and NLP.
"""
)

st.divider()

# ==========================================================
# Sidebar
# ==========================================================

st.sidebar.header("Upload Resume")

uploaded_resume = st.sidebar.file_uploader(
    "Upload PDF Resume",
    type=["pdf"]
)

st.sidebar.markdown("---")

# ==========================================================
# Job Description
# ==========================================================

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

# ==========================================================
# Analyze Button
# ==========================================================

if st.button("Analyze Resume"):

    if uploaded_resume is None:

        st.error("Please upload a resume.")

    elif job_description.strip() == "":

        st.error("Please paste a Job Description.")

    else:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as tmp:

            tmp.write(uploaded_resume.read())

            resume_path = tmp.name

        with st.spinner("Analyzing Resume..."):

            result = analyze_resume(
                resume_path,
                job_description
            )

        st.success("Analysis Completed!")

        st.divider()

        # ==================================================
        # Candidate Information
        # ==================================================

        st.header("Candidate Information")

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Name:**", result["candidate_name"])
            st.write("**Email:**", result["email"])

        with col2:

            st.write("**Phone:**", result["phone"])
            st.write("**Category:**", result["category"])

        st.divider()

        # ==================================================
        # Resume Score
        # ==================================================

        st.header("Resume Score")
        score = result["resume_score"]["resume_score"]
        similarity = result["similarity"]["similarity_percentage"]
        skill_match = result["skill_match_percentage"]

        fig = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=score,

                title={'text':"Resume Score"},

                gauge={

                    'axis':{'range':[0,100]},

                    'bar':{'color':'green'},

                    'steps':[

                        {'range':[0,40],'color':'red'},

                        {'range':[40,70],'color':'orange'},

                        {'range':[70,100],'color':'green'}

                    ]
                }
            )
        )

        st.plotly_chart(

            fig,

            use_container_width=True
        )

        

        # st.metric(
        #     label="Overall Resume Score",
        #     value=f"{score}/100"
        # )
        
        col1,col2,col3=st.columns(3)

        with col1:
            st.metric(

                "Resume Score",

                f"{score}%"

            )

        with col2:

            st.metric(

                "Similarity",

                f"{similarity}%"

            )

        with col3:

            st.metric(

                "Skill Match",

                f"{skill_match}%"
            )
        
        st.progress(score / 100)

        st.write(
            "Grade:",
            result["resume_score"]["grade"]
        )

        st.divider()

        # ==================================================
        # Similarity
        # ==================================================

        # st.header("Job Description Similarity")

        # similarity = result["similarity"]["similarity_percentage"]

        # st.metric(
        #     "Similarity",
        #     f"{similarity}%"
        # )

        # st.progress(similarity / 100)

        # st.divider()

        # ==================================================
        # Skills
        # ==================================================

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Matching Skills")

            for skill in result["matching_skills"]:

                st.success(skill)

        with col2:

            st.subheader("Missing Skills")

            for skill in result["missing_skills"]:

                st.error(skill)

        st.divider()

        labels = [
            "Matching Skills",
            "Missing Skills"
        ]

        values = [
            len(result["matching_skills"]),
            len(result["missing_skills"])
        ]

        fig = px.pie(
            names=labels,
            values=values,
            hole=0.5,
            title="Skill Match Analysis"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ==================================================
        # Suggestions
        # ==================================================

        st.header("Suggestions")

        for suggestion in result["suggestions"]:

            st.info(suggestion)

        st.divider()

        # ==================================================
        # Resume Skills
        # ==================================================

        with st.expander("Resume Skills"):

            st.write(result["resume_skills"])

        # ==================================================
        # Common Keywords
        # ==================================================

        with st.expander("Common Keywords"):

            st.write(
                result["similarity"]["top_common_keywords"]
            )

        os.remove(resume_path)