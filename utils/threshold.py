# utils/threshold.py

def apply_threshold(result, threshold=0.7):
    """
    Decide final output based on confidence score
    """

    confidence = result["confidence"]
    label = result["label"]

    # If model already says unsafe and high confidence
    if label == "unsafe" and confidence >= threshold:
        return {
            "final_label": "blocked",
            "reason": result["category"],
            "confidence": confidence
        }

    # Otherwise allow
    return {
        "final_label": "allowed",
        "reason": "safe",
        "confidence": confidence
    }


# 🔍 Test
if __name__ == "__main__":
    test_cases = [
        {"label": "unsafe", "category": "harmful", "confidence": 0.9},
        {"label": "unsafe", "category": "harmful", "confidence": 0.5},
        {"label": "safe", "category": "safe", "confidence": 0.8}
    ]

    for case in test_cases:
        result = apply_threshold(case, threshold=0.7)
        print("\nInput :", case)
        print("Output:", result)