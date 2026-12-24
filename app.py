
import streamlit as st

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


# Sidebar
with st.sidebar:
    st.title("CareerMatch AI")

    st.write("Intelligent Resume Analyzer")

    st.divider()

    st.subheader("About")

    st.write(
        "Analyze your skills and identify "
        "missing job requirements."
    )

    st.caption("Version 0.2")


# Main heading
st.title("CareerMatch AI 🪪")

st.write(
    "Analyze your resume skills and discover "
    "how well they match job requirements."
)

st.divider()


# Candidate information
candidate_name = st.text_input(
    "Candidate Name",
    placeholder="Enter your name"
)

job_title = st.text_input(
    "Target Job Title",
    placeholder="Software Engineer Intern"
)


# Input columns
col1, col2 = st.columns(2)


with col1:
    st.subheader("Your Resume")

    uploaded_file = st.file_uploader(
        "Upload your CV (Optional)",
        type=["pdf"]
    )

    if uploaded_file is not None:
        st.success(
            f"Uploaded: {uploaded_file.name}"
        )

        st.info(
            "PDF text extraction will be "
            "available in the next version."
        )

    cv_input = st.text_area(
        "Enter your current skills",
        placeholder="Python, Java, SQL, Flutter",
        height=180
    )


with col2:
    st.subheader("Job Requirements")

    job_description = st.text_area(
        "Job Description (Optional)",
        placeholder="Paste the job description here...",
        height=120
    )

    job_input = st.text_area(
        "Enter required skills",
        placeholder="Python, SQL, Git, FastAPI",
        height=120
    )


# Analyze button
analyze_button = st.button(
    "Analyze Skills",
    type="primary",
    use_container_width=True
)


# Analysis
if analyze_button:

    cv_skills = clean_skills(cv_input)
    job_skills = clean_skills(job_input)

    if not cv_skills:
        st.warning("Please enter your current skills.")

    elif not job_skills:
        st.warning("Please enter the required job skills.")

    else:

        matched, missing = analyze_skills(
            cv_skills,
            job_skills
        )

        score = calculate_score(
            matched,
            job_skills
        )

        match_level = get_match_level(score)

        st.divider()

        st.header("Analysis Results")

        st.success("Analysis completed successfully!")

        st.write(
            f"**Candidate:** "
            f"{candidate_name or 'Not specified'}"
        )

        st.write(
            f"**Target Role:** "
            f"{job_title or 'Not specified'}"
        )


        # Result metrics
        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Skill Match Score",
            f"{score:.1f}%"
        )

        metric2.metric(
            "Matching Skills",
            len(matched)
        )

        metric3.metric(
            "Missing Skills",
            len(missing)
        )


        # Progress bar
        st.progress(score / 100)

        st.write(f"**Match Level:** {match_level}")

        st.divider()


        # Skill results
        result1, result2 = st.columns(2)

        with result1:
            st.subheader("Matching Skills")

            if matched:
                for skill in matched:
                    st.success(skill)
            else:
                st.info("No matching skills found.")


        with result2:
            st.subheader("Missing Skills")

            if missing:
                for skill in missing:
                    st.warning(skill)
            else:
                st.success("All required skills matched!")


        # Recommendations
        st.divider()

        st.subheader("Recommendations")

        if missing:
            st.write(
                "Consider learning or improving "
                "the following skills:"
            )

            for skill in missing:
                st.write(f"- {skill}")

        else:
            st.success(
                "Your listed skills cover "
                "all the entered requirements."
            )


# Footer
st.divider()

st.caption(
    "CareerMatch AI | Developed using Python and Streamlit"
)
