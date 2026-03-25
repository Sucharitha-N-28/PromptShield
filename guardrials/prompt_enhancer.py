# guardrails/prompt_enhancer.py

def enhance_prompt(prompt):
    """
    Improve vague or short prompts into structured prompts
    """

    words = prompt.split()
    prompt_lower = prompt.lower()

    # Case 1: Already starts with 'explain'
    if prompt_lower.startswith("explain"):
        return f"{prompt} clearly with examples and key points."

    # Case 2: Question prompts
    if prompt_lower.startswith(("how", "what", "why", "when", "where")):
        return f"{prompt} Provide a detailed explanation with examples and key points."

    # Case 3: Very short prompt
    if len(words) <= 2:
        return f"Explain {prompt} in simple terms with examples."

    # Case 4: Medium prompt
    if len(words) <= 5:
        if prompt_lower.startswith("give"):
            return f"{prompt} with clear explanation and examples."
        return f"Explain {prompt} clearly with examples and key points."

    return prompt

def prompt_quality_score(prompt):
    """
    Simple scoring based on length and clarity
    """
    words = prompt.split()

    if len(words) <= 2:
        return 20
    elif len(words) <= 5:
        return 50
    else:
        return 80


# 🔍 Test
if __name__ == "__main__":
    user_input = input("Enter your prompt: ")

    enhanced = enhance_prompt(user_input)
    score = prompt_quality_score(user_input)

    print("\nOriginal :", user_input)
    print("Enhanced:", enhanced)
    print("Score   :", score)