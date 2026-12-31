
from services.gemini_helper import generate_ai_response
from prompts.roadmap_prompt import (
    get_roadmap_prompt
)


def generate_roadmap(current_skills, target_role):

    prompt = get_roadmap_prompt(
        current_skills,
        target_role
    )

    result=generate_ai_response(prompt)
    return result
    