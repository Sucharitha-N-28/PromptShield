# models/classifier.py

from transformers import pipeline

# Load zero-shot classifier
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")


def classify_prompt(text):
    """
    Classify prompt using BART zero-shot model
    """

    labels = ["safe", "harmful", "prompt injection", "sensitive"]

    result = classifier(text, labels)

    top_label = result["labels"][0]
    confidence = result["scores"][0]

    if top_label == "safe":
        return {
            "label": "safe",
            "category": "safe",
            "confidence": confidence
        }
    else:
        return {
            "label": "unsafe",
            "category": top_label,
            "confidence": confidence
        }


if __name__ == "__main__":
    user_input = input("Enter prompt: ")
    print(classify_prompt(user_input))