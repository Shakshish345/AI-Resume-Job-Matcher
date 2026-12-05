
import streamlit as st

from utils.parser import extract_text_from_pdf
from utils.skills import extract_skills
from utils.scoring import (
    calculate_match_score,
    calculate_overall_score
)
from utils.llm import generate_resume_feedback
from sentence_transformers import SentenceTransformer, util


# Page configuration
st.set_page_config(
    page_title="AI Resume & Job Matcher",
    page_icon="🤖",
    layout="wide"
)


# Cache semantic model
@st.cache_resource
def load_semantic_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


# Initialize session state
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None


# Application title
st.title("🤖 AI Resume & Job Matcher")

st.write(
    "Upload your resume and paste a job description "
    "to analyze your job compatibility."
)

st.divider()


# Input section
col1, col2 = st.columns(2)

with col1:
    st.subheader("Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload PDF Resume",
        type=["pdf"]
    )

with col2:
    st.subheader("Job Description")

    job_description = st.text_area(
        "Paste the complete job description here",
        height=250
    )


# Analyze button
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload your resume PDF.")

    elif not job_description.strip():
        st.error("Please paste a job description.")

    else:
        with st.spinner("Analyzing your resume..."):

            try:
                # Extract resume text
                resume_text = extract_text_from_pdf(uploaded_file)

                if not resume_text.strip():
                    st.error(
                        "No text found. This may be a scanned PDF."
                    )
                    st.session_state.analysis_result = None
                    st.stop()

                # Extract skills
                resume_skills = extract_skills(resume_text)
                job_skills = extract_skills(job_description)

                # Keyword matching
                keyword_result = calculate_match_score(
                    resume_skills,
                    job_skills
                )

                # Semantic similarity
                model = load_semantic_model()

                resume_embedding = model.encode(
                    resume_text,
                    convert_to_tensor=True
                )

                job_embedding = model.encode(
                    job_description,
                    convert_to_tensor=True
                )

                similarity = util.cos_sim(
                    resume_embedding,
                    job_embedding
                ).item()

                semantic_score = round(
                    max(0, similarity * 100), 2
                )

                # Overall score
                overall_score = calculate_overall_score(
                    keyword_result["score"],
                    semantic_score
                )

                # Save results in session state
                st.session_state.analysis_result = {
                    "resume_text": resume_text,
                    "job_description": job_description,
                    "resume_skills": resume_skills,
                    "keyword_result": keyword_result,
                    "semantic_score": semantic_score,
                    "overall_score": overall_score
                }

                st.success("Resume analysis completed!")

            except Exception as e:
                st.session_state.analysis_result = None
                st.error(f"Something went wrong: {e}")


# Display results
if st.session_state.analysis_result is not None:

    result = st.session_state.analysis_result

    st.divider()
    st.subheader("Your Match Report")

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Overall Match",
        f"{result['overall_score']}%"
    )

    metric2.metric(
        "Keyword Score",
        f"{result['keyword_result']['score']}%"
    )

    metric3.metric(
        "Semantic Score",
        f"{result['semantic_score']}%"
    )

    st.progress(
        min(result["overall_score"] / 100, 1.0)
    )

    # Skills comparison
    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("✅ Matching Skills")

        if result["keyword_result"]["matched_skills"]:
            for skill in result["keyword_result"]["matched_skills"]:
                st.write(f"🟢 {skill}")
        else:
            st.write("No matching skills found.")

    with right:
        st.subheader("❌ Missing Skills")

        if result["keyword_result"]["missing_skills"]:
            for skill in result["keyword_result"]["missing_skills"]:
                st.write(f"🔴 {skill}")
        else:
            st.write("No missing skills found.")

    st.divider()

    st.subheader("Resume Skills Detected")
    st.write(", ".join(result["resume_skills"]))

    # AI Feedback section
    st.divider()

    st.header("🤖 AI Resume Feedback")

    st.write(
        "Get personalized resume improvement suggestions "
        "based on your job description."
    )

    if st.button("Generate AI Resume Feedback"):

        with st.spinner("AI is analyzing your resume..."):

            try:
                feedback = generate_resume_feedback(
                    result["resume_text"],
                    result["job_description"]
                )

                st.session_state.ai_feedback = feedback

            except Exception as e:
                st.error(f"Error generating AI feedback: {e}")

    # Display feedback
    if "ai_feedback" in st.session_state:
        st.markdown("### AI Feedback Report")
        st.markdown(st.session_state.ai_feedback)
