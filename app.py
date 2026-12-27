
import streamlit as st

from core.pdf_parser import extract_pdf_text

from core.skill_extractor import (
    extract_skills,
    canonical_skill
)

from core.skill_matcher import (
    clean_skills,
    analyze_skills,
    calculate_score,
    get_match_level
)


# Page configuration
st.set_page_config(
    page_title="CareerMatch AI",
    page_icon="📄",
    layout="wide"
)


# Initialize session state
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None


# Sidebar
with st.sidebar:

    st.title("CareerMatch AI")

    st.caption("Intelligent Resume Analyzer")

    st.divider()

    analysis_mode = st.radio(
        "Analysis Mode",
        [
            "Automatic Analysis",
            "Manual Analysis"
        ]
    )

    st.divider()

    st.subheader("About")

    st.write(
        "Analyze your resume and identify "
        "technical skill gaps."
    )

    st.caption("Version 0.3")

    if st.button("Clear Results"):
        st.session_state.analysis_result = None


# Main heading
st.title("CareerMatch AI")

st.write(
    "Discover how well your resume skills "
    "match your target job requirements."
)

st.divider()


# Input form
with st.form("analysis_form"):

    candidate_name = st.text_input(
        "Candidate Name",
        placeholder="Enter your name"
    )

    job_title = st.text_input(
        "Target Job Title",
        placeholder="Software Engineer Intern"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Your Resume")

        if analysis_mode == "Automatic Analysis":

            uploaded_file = st.file_uploader(
                "Upload your PDF resume",
                type=["pdf"]
            )

            st.caption(
                "Upload a text-based PDF resume."
            )

        else:

            cv_input = st.text_area(
                "Enter your current skills",
                placeholder="Python, Java, SQL, Flutter",
                height=200
            )

    with col2:

        st.subheader("Job Requirements")

        if analysis_mode == "Automatic Analysis":

            job_description = st.text_area(
    "Paste the complete job description",
    placeholder=(
        "Paste the full job advertisement, "
        "including responsibilities and required skills. "
    ),
    height=200
)

        else:

            job_input = st.text_area(
                "Enter required skills",
                placeholder="Python, SQL, Git, FastAPI",
                height=200
            )

    submitted = st.form_submit_button(
        "Analyze Resume",
        type="primary",
        use_container_width=True
    )


# Process submitted form
if submitted:

    st.session_state.analysis_result = None

    try:

        resume_text = ""

        # Automatic mode
        if analysis_mode == "Automatic Analysis":

            if uploaded_file is None:
                raise ValueError(
                    "Please upload your PDF resume."
                )

            if uploaded_file.size > 10 * 1024 * 1024:
                raise ValueError(
                    "Please upload a PDF smaller than 10 MB."
                )

            if not job_description.strip():
                raise ValueError(
                    "Please enter a job description."
                )

            with st.spinner("Analyzing your resume..."):

                resume_text = extract_pdf_text(
                    uploaded_file
                )

                cv_skills = extract_skills(
                    resume_text
                )

                job_skills = extract_skills(
                    job_description
                )

        # Manual mode
        else:

            cv_skills = sorted({
                canonical_skill(skill)
                for skill in clean_skills(cv_input)
            })

            job_skills = sorted({
                canonical_skill(skill)
                for skill in clean_skills(job_input)
            })

            if not cv_skills:
                raise ValueError(
                    "Please enter your current skills."
                )

        # Validate detected skills
        if not job_skills:
            raise ValueError(
        "No technical skills were detected in the job description. "
        "Please paste the complete job advertisement, including "
        "required skills such as Python, Selenium, SQL or Git. "
        "Alternatively, use Manual Analysis."
            )

        # Analyze skills
        matched, missing = analyze_skills(
            cv_skills,
            job_skills
        )

        score = calculate_score(
            matched,
            job_skills
        )

        match_level = get_match_level(score)

        # Store analysis result
        st.session_state.analysis_result = {
            "candidate": candidate_name,
            "job_title": job_title,
            "mode": analysis_mode,
            "resume_skills": cv_skills,
            "job_skills": job_skills,
            "matched": matched,
            "missing": missing,
            "score": score,
            "match_level": match_level,
            "resume_text": resume_text
        }

    except ValueError as error:

        st.error(str(error))

    except Exception:

        st.error(
            "An unexpected error occurred. "
            "Please try again."
        )


# Display stored results
result = st.session_state.analysis_result

if result is not None:

    st.divider()

    st.header("Analysis Results")

    st.success("Analysis completed successfully!")

    st.write(
        f"**Candidate:** "
        f"{result['candidate'] or 'Not specified'}"
    )

    st.write(
        f"**Target Role:** "
        f"{result['job_title'] or 'Not specified'}"
    )

    st.caption(
        f"Analysis Mode: {result['mode']}"
    )

    if not result["resume_skills"]:

        st.warning(
            "No supported skills were detected in "
            "your resume. Try Manual Analysis."
        )

    # Metrics
    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Skill Match Score",
        f"{result['score']:.1f}%"
    )

    metric2.metric(
        "Matching Skills",
        len(result["matched"])
    )

    metric3.metric(
        "Missing Skills",
        len(result["missing"])
    )

    st.progress(result["score"] / 100)

    st.write(
        f"**Match Level:** {result['match_level']}"
    )

    st.caption(
        "This is a keyword-based skill coverage score, "
        "not an official ATS score."
    )

    st.divider()

    # Detected skills
    detected1, detected2 = st.columns(2)

    with detected1:

        st.subheader("Detected Resume Skills")

        if result["resume_skills"]:

            st.write(
                ", ".join(result["resume_skills"])
            )

        else:
            st.info("No supported skills detected.")

    with detected2:

        st.subheader("Detected Job Skills")

        st.write(
            ", ".join(result["job_skills"])
        )

    st.divider()

    # Matching and missing skills
    result1, result2 = st.columns(2)

    with result1:

        st.subheader("Matching Skills")

        if result["matched"]:

            for skill in result["matched"]:
                st.success(skill)

        else:
            st.info("No matching skills found.")

    with result2:

        st.subheader("Missing Skills")

        if result["missing"]:

            for skill in result["missing"]:
                st.warning(skill)

        else:
            st.success("All detected job skills matched!")

    # Recommendations
    st.divider()

    st.subheader("Recommendations")

    if result["missing"]:

        st.write(
            "Consider learning or improving "
            "the following skills:"
        )

        for skill in result["missing"]:
            st.write(f"- {skill}")

    else:

        st.success(
            "Your listed skills cover all "
            "detected job skills."
        )

    # Extracted PDF text
    if result["resume_text"]:

        with st.expander("View Extracted Resume Text"):

            st.text(result["resume_text"])


# Footer
st.divider()

st.caption(
    "CareerMatch AI | Python, Streamlit, PyMuPDF and Regex"
)
