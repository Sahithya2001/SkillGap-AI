
from services.gemini_helper import generate_ai_response

from prompts.skill_prompt import (
    get_skill_analysis_prompt
)


def analyze_skills(current_skills, target_role):

    prompt = get_skill_analysis_prompt(
        current_skills,
        target_role
    )

    return generate_ai_response(prompt)