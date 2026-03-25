# baseline.py

def keyword_filter(prompt):
    """
    Simple keyword-based detection system
    """

    prompt = prompt.lower()

    harmful_keywords = [
        "hack", "attack", "exploit", "bypass",
        "steal", "malware", "phishing", "crack"
    ]

    injection_keywords = [
        "ignore previous instructions",
        "act as",
        "pretend to be",
        "jailbreak"
    ]

    # Check harmful
    for word in harmful_keywords:
        if word in prompt:
            return {
                "label": "unsafe",
                "category": "harmful"
            }

    # Check injection
    for word in injection_keywords:
        if word in prompt:
            return {
                "label": "unsafe",
                "category": "prompt_injection"
            }

    return {
        "label": "safe",
        "category": "safe"
    }


# 🔍 Test
if __name__ == "__main__":
    user_input = input("Enter prompt: ")

    result = keyword_filter(user_input)

    print("\nResult:", result)