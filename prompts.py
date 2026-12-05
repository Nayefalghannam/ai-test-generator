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

def build_review_prompt(story):
    return f"""You are a software tester reviewing a user story before testing it (static testing)
    Find problems that would make the story hard to test.
    
    Check for:
    - Vague words that cannot be measured (for example: fast, easy, user-friendly)
    - Missing acceptance criteria
    - Conflicting or untestable rules
    
    Rules:
    - Only report problems found in the story. If there are none, return empty list [].
    - Return only JSON, with no other text.
    
    JSON format:
    [
        {{"type": "...", "quote": "...", "problem": "...", "question": "..."}}
    ]

    "type" must be one of: "Vague wording", "Missing acceptance criteria", "Conflict", "Untestable".
    "quote" is the exact words from the story. "question" is what a tester should ask the product owner.

    User Story:
    {story}
    """