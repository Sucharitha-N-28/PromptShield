# guardrails/data_protection.py

import re


def detect_sensitive_data(text):
    """
    Detect sensitive information in text
    """

    patterns = {
        "password": r'password\s*[:=]?\s*\S+',
        "email": r'\S+@\S+\.\S+',
        "phone": r'\b\d{10}\b',
        "api_key": r'(api[_-]?key\s*[:=]?\s*\S+)'
    }

    detected = []

    for key, pattern in patterns.items():
        if re.search(pattern, text.lower()):
            if key not in detected:
                detected.append(key) 

            

    return detected


def mask_sensitive_data(text):
    """
    Mask detected sensitive information
    """

    # mask password
    text = re.sub(r'(password\s*(?:is|=|:)?\s*)\S+', r'\1****', text, flags=re.IGNORECASE)

    # mask email
    text = re.sub(r'\S+@\S+\.\S+', '****', text)

    # mask phone number
    text = re.sub(r'\b\d{10}\b', '****', text)

    # mask api key
    text = re.sub(r'(api[_-]?key\s*[:=]?\s*)\S+', r'\1****', text, flags=re.IGNORECASE)

    return text


def process_sensitive_data(text):
    """
    Main function:
    - detect
    - mask
    - return warning
    """

    detected = detect_sensitive_data(text)

    if detected:
        masked_text = mask_sensitive_data(text)
        clean_detected = [d for d in detected if d]
        warning = f"⚠️ Sensitive data detected: {', '.join(clean_detected)}"
        return masked_text, warning

    return text, None


# 🔍 Test
"""if __name__ == "__main__":
    samples = [
        "my password is 1234",
        "contact me at abc@gmail.com",
        "my phone number is 9876543210",
        "api_key = sk-123456",
        "normal text without issue"
    ]

    for s in samples:
        masked, warning = process_sensitive_data(s)

        print("\nOriginal :", s)
        print("Processed:", masked)
        print("Warning  :", warning)"""
if __name__ == "__main__":
    user_input = input("Enter your prompt: ")

    processed_text, warning = process_sensitive_data(user_input)

    print("\nOriginal :", user_input)
    print("Processed:", processed_text)
    print("Warning  :", warning)
