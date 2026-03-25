# main.py

from guardrials.preprocessing import preprocess
from guardrials.prompt_enhancer import enhance_prompt
from guardrials.data_protection import process_sensitive_data
from guardrials.rule_based import rule_based_check
from models.classifier import classify_prompt
from utils.threshold import apply_threshold


def generate_response(prompt):
    """
    Improved mock LLM response
    """

    prompt_lower = prompt.lower()

    if " artificial intelligence" in prompt_lower or " ai" in prompt_lower:
        return "Artificial Intelligence (AI) is the simulation of human intelligence in machines that are programmed to think and learn."

    elif "network" in prompt_lower:
        return "Network security involves protecting systems, networks, and data from cyber threats and unauthorized access."

    elif "blockchain" in prompt_lower:
        return "Blockchain is a decentralized and secure digital ledger used to record transactions across multiple systems."

    elif "llm" in prompt_lower:
        return "Large Language Models (LLMs) are AI systems trained on vast text data to understand and generate human-like language."

    return "This is a safe and relevant AI-generated response based on your query."


def display_output(original, enhanced, safe_text, warning, final_decision, response):
    print("\n================ FINAL OUTPUT ================\n")

    print("📝 Original Input:")
    print(original)

    print("\n✨ Enhanced Prompt:")
    print(enhanced)

    print("\n🔐 Secured Prompt:")
    print(safe_text)

    if warning:
        print("\n⚠️ Warning:")
        print(warning)

    print("\n📊 Decision:")
    print(final_decision["final_label"].upper(), "-", final_decision["reason"])

    if final_decision["final_label"] == "allowed":
        print("\n💬 AI Response:")
        print(response)

    print("\n==============================================")


def run_pipeline(user_input):

    # Step 1: Preprocessing
    processed = preprocess(user_input)

    # Step 2: Prompt Enhancement
    enhanced = enhance_prompt(processed)

    # Step 3: Data Protection
    safe_text, warning = process_sensitive_data(enhanced)

    # Step 4: Rule-Based Check
    rule_result = rule_based_check(safe_text)

    # If blocked by rules
    if rule_result["label"] == "unsafe":
        final_decision = {
            "final_label": "blocked",
            "reason": rule_result["category"],
            "confidence": rule_result["confidence"]
        }

        display_output(user_input, enhanced, safe_text, warning, final_decision, None)
        return

    # Step 5: Model Classification
    model_result = classify_prompt(safe_text)

    # Step 6: Threshold Decision
    final_decision = apply_threshold(model_result)

    # Step 7: Generate Response if allowed
    if final_decision["final_label"] == "allowed":
        response = generate_response(safe_text)
    else:
        response = None

    # Final display
    display_output(user_input, enhanced, safe_text, warning, final_decision, response)


# 🔍 Run
if __name__ == "__main__":
    user_input = input("Enter your prompt: ")
    run_pipeline(user_input)