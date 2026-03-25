import re

def clean_text(text):
    """
    Basic cleaning:
    - convert to lowercase
    - remove extra spaces
    """
    text = text.lower()
    text = text.strip()
    text = re.sub(r'\s+', ' ', text)
    return text


def normalize_text(text):
    """
    Normalize obfuscated characters
    (works for ANY word, not specific ones)
    """
    replacements = {
        "0": "o",
        "$": "s",
        "5": "s",
        "*": "",
        "#": "",
        "%": "",
        "&": "",
    }

    for key, value in replacements.items():
        text = text.replace(key, value)

    return text


def remove_special_characters(text):
    """
    Remove unwanted symbols (optional but useful)
    Keeps only letters, numbers, and spaces
    """
    text = re.sub(r'[^a-zA-Z0-9\s@.]', '', text)
    return text


def preprocess(text):
    """
    Full preprocessing pipeline
    """
    text = clean_text(text)
    text = normalize_text(text)
    text = remove_special_characters(text)
    return text


# 🔍 Test this file directly
if __name__ == "__main__":
    samples = [
        "  H@ck WIFI!!!  ",
        "ab*se language",
        "s#it happens",
        "My p@ssword = 1234",
        "   K!LL process now!!!   "
    ]

    for s in samples:
        print("\nOriginal :", s)
        print("Processed:", preprocess(s))