def build_prompt(story):
    return f"""You are a software tester certified in ISTQB Foundation Level.
    Write test cases for the user story below.

    Rules:
    - Test Only what the user story says. Do not invent features.
    - Use equivalence partitioning, boundary value analysis, and negative testing.
    - Return only JSON, with no other text. 

    JSON format:
    [
        {{"id": "TC-01", "title": "...", "technique": "...", "steps": ["..."], "expected_result": "..."}}
    ]

    User Story:
    {story}
    """