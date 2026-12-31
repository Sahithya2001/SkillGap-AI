def get_roadmap_prompt(current_skills, target_role):
    
    prompt = f"""
    You are an expert AI career advisor.

    Current Skills: {current_skills}
    Target Role: {target_role}


    Based on the missing skills,
    create a personalized learning roadmap.

    Divide it into:
    1. First 30 days
    2. Next 30 days
    3. Final 30 days

    For every skill provide:
    - What to learn
    - Why it is important
    - Practical exercises
    - Free learning resources
    - Expected outcome
    """

    return prompt