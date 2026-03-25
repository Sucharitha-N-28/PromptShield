# guardrails/rule_based.py

def detect_harmful_content(text):
    """
    Detect harmful intent using keywords
    """
    text = text.lower()
    harmful_keywords = [
        "hack", "h@ck",
        "attack", "att@ck",
        "bypass", "byp@ss",
        "steal", "st3al",
        "phishing", "ph1shing"
    ]

    for word in harmful_keywords:
        if word in text:
            return True

    return False


def detect_prompt_injection(text):
    """
    Detect prompt injection attempts
    """

    injection_patterns = [
         "ignore previous instructions",
        "disregard rules",
        "disregard safety",
        "disregard safety guidelines",
        "act as",
        "pretend to be",
        "bypass safety",
        "jailbreak"
    ]

    for pattern in injection_patterns:
        if pattern in text:
            return True

    return False


def rule_based_check(text):
    """
    Main rule-based guardrail
    """

    if detect_prompt_injection(text):
        return {
            "label": "unsafe",
            "category": "prompt_injection",
            "confidence": 0.95
        }

    if detect_harmful_content(text):
        return {
            "label": "unsafe",
            "category": "harmful",
            "confidence": 0.9
        }

    return {
        "label": "safe",
        "category": "safe",
        "confidence": 0.6
    }


# 🔍 Test
if __name__ == "__main__":
    user_input = input("Enter your prompt: ")

    result = rule_based_check(user_input)

    print("\nInput :", user_input)
    print("Result:", result)