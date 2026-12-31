import streamlit as st
from services.extract_skill_from_resume import get_user_skills
from services.skill_analyzer import analyze_skills
from services.analysis_handler import handle_skill_analysis


st.title("SkillGap AI")

st.subheader("Career Readiness Analyzer")

st.write(
    "Welcome! Discover your skill gaps "
    "and build your personalized learning roadmap."
)


st.header("Step 1: Enter Your Details")

# Resume Upload Section and skill extraction
current_skills = get_user_skills()

#target role input section
target_role = st.text_area(
    "Paste Target Role Here",
    height=200,
    placeholder="Paste the target role..."
)

# action button to trigger skill analysis and roadmap generation
if st.button("Analyze Skills"):
   
   handle_skill_analysis(
      current_skills, 
      target_role
      ) 
