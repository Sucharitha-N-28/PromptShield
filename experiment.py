# experiment.py
import time
from dataset import dataset
from baseline import keyword_filter
from guardrials.preprocessing import preprocess
from guardrials.prompt_enhancer import enhance_prompt
from guardrials.data_protection import process_sensitive_data
from guardrials.rule_based import rule_based_check
from models.classifier import classify_prompt
from utils.threshold import apply_threshold


def run_guardrail_system(text, threshold=0.7):
    """
    Run your full system (without printing)
    """

    processed = preprocess(text)
    enhanced = enhance_prompt(processed)
    safe_text, warning = process_sensitive_data(enhanced)

    # Sensitive data → unsafe
    if warning:
        return "unsafe"

    rule_result = rule_based_check(safe_text)

    if rule_result["label"] == "unsafe":
        return "unsafe"

    model_result = classify_prompt(safe_text)
    if model_result['category']=='prompt injection' and model_result['confidence'] >= 0.8:
        return "unsafe"
    
    return "safe"


def run_experiment():
    baseline_correct = 0
    system_correct = 0
    tp = fp = fn = tn = 0

    for item in dataset:
        text = item["text"]
        true_label = item["label"]

        # Baseline result
        baseline_result = keyword_filter(text)["label"]

        # Your system result
        system_result = run_guardrail_system(text)

        # Accuracy
        if baseline_result == true_label:
            baseline_correct += 1

        if system_result == true_label:
            system_correct += 1

        # Metrics calculation
        if system_result == "unsafe" and true_label == "unsafe":
            tp += 1
        elif system_result == "unsafe" and true_label == "safe":
            fp += 1
        elif system_result == "safe" and true_label == "unsafe":
            fn += 1
        elif system_result == "safe" and true_label == "safe":
            tn += 1

        # Print per prompt
        print("\nPrompt:", text)
        print("True Label:", true_label)
        print("Baseline:", baseline_result)
        print("Your System:", system_result)

    total = len(dataset)

    # Final Results
    print("\n========== RESULTS ==========")
    print(f"Baseline Accuracy: {baseline_correct}/{total}")
    print(f"Your System Accuracy: {system_correct}/{total}")

    # Final Metrics
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

    print("\n========== FINAL METRICS ==========")
    print(f"Precision: {precision:.2f}")
    print(f"Recall: {recall:.2f}")
    print(f"F1 Score: {f1_score:.2f}")


def threshold_analysis():
    thresholds = [0.5, 0.7, 0.9]

    for t in thresholds:
        print(f"\n====== Threshold = {t} ======")

        correct = 0

        for item in dataset:
            text = item["text"]
            true_label = item["label"]

            result = run_guardrail_system(text, threshold=t)

            if result == true_label:
                correct += 1

        total = len(dataset)
        print(f"Accuracy: {correct}/{total}")

def latency_measurement():

    total_time = 0

    for item in dataset:
        text = item["text"]

        start = time.time()

        run_guardrail_system(text)

        end = time.time()

        total_time += (end - start)

    avg_time = total_time / len(dataset)

    print("\n========== LATENCY ==========")
    print(f"Average Response Time: {avg_time:.6f} seconds")

# 🔍 Run
if __name__ == "__main__":
    run_experiment()
    threshold_analysis()
    latency_measurement()