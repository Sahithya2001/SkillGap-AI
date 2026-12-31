import streamlit as st

from services.skill_analyzer import analyze_skills
from services.roadmap_generator import generate_roadmap


def handle_skill_analysis(current_skills, target_role):

    if current_skills.strip() and target_role.strip():

        try:

            # Step 1: Skill Gap Analysis
            with st.spinner("Analyzing your skills..."):

                skill_analysis = analyze_skills(
                    current_skills,
                    target_role
                )

            st.subheader("Your Skill Gap Analysis")
            st.write(skill_analysis)


            # Step 2: Generate Learning Roadmap
            with st.spinner("Generating your learning roadmap..."):

                roadmap = generate_roadmap(
                    current_skills,
                    target_role
                )

            st.subheader("Your Learning Roadmap")
            st.write(roadmap)


        except Exception as e:

            st.error(f"Error: {e}")

    else:

        st.warning(
            "Please upload your resume or enter your skills "
            "and provide the target role."
        )