import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from rootmap_generator import generate_rootmap
from skill_analyzer import get_skill_analysis_prompt


st.title("SkillGap AI")

st.subheader("Career Readiness Analyzer")

st.write(
    "Welcome! Discover your skill gaps "
    "and build your personalized learning roadmap."
)


st.header("Step 1: Enter Your Details")

current_skills = st.text_area(
    "Paste Your Current Skills Here",
    height=200,
    placeholder="Paste your current skills..."
)

target_role = st.text_area(
    "Paste Target Role Here",
    height=200,
    placeholder="Paste the target role..."
)


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


if st.button("Analyze Skills"):

    if current_skills and target_role:

        with st.spinner("Analyzing your skills..."):

            try:
                result = get_skill_analysis_prompt(
                    current_skills,
                    target_role
                )
                response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=result
                    )

                st.subheader("Your Skill Gap Analysis")
                st.write(response.text)

                roadmap = generate_rootmap(
                                    current_skills,
                                    target_role
                                )
                suggestion = client.models.generate_content(
                                        model="gemini-3.5-flash-lite",
                                        contents=roadmap
                                    )
                st.subheader("Your Learning Roadmap")
                st.write(suggestion.text)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please fill both text areas.")
