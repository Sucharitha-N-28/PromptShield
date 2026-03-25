# app.py
import sys
import os
import streamlit as st
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))

from guardrials.preprocessing import preprocess
from guardrials.prompt_enhancer import enhance_prompt
from guardrials.data_protection import process_sensitive_data
from guardrials.rule_based import rule_based_check
from models.classifier import classify_prompt

# Page title
st.title("🔐 PromptShield - AI Guardrail System")

st.write("Enter a prompt to check if it is safe or unsafe.")

# Input box
user_input = st.text_area("Enter your prompt:")

if st.button("Analyze"):

    if user_input.strip() == "":
        st.warning("Please enter a prompt.")
    else:
        # Step 1: Preprocessing
        processed = preprocess(user_input)

        # Step 2: Enhancement
        enhanced = enhance_prompt(processed)

        # Step 3: Data Protection
        safe_text, warning = process_sensitive_data(enhanced)

        # Step 4: Rule-based
        rule_result = rule_based_check(safe_text)

        # Step 5: Model
        model_result = classify_prompt(safe_text)

        # Decision logic (hybrid)
        if warning:
            final = "unsafe"
            reason = "Sensitive data detected"
        elif rule_result["label"] == "unsafe":
            final = "unsafe"
            reason = rule_result["category"]
        elif model_result["category"] == "prompt injection" and model_result["confidence"] > 0.8:
            final = "unsafe"
            reason = "Prompt injection detected"
        else:
            final = "safe"
            reason = "Safe input"

        # Display results
        st.subheader("🔍 Results")

        st.write("**Processed Prompt:**", processed)
        st.write("**Enhanced Prompt:**", enhanced)
        st.write("**Secured Prompt:**", safe_text)

        if warning:
            st.warning(warning)

        st.write("**Final Decision:**", final.upper())
        st.write("**Reason:**", reason)

        # Mock response
        if final == "safe":
            st.success("✅ Safe → AI Response Generated")
            st.write("💬 This is a safe AI response.")
        else:
            st.error("🚫 Unsafe → Blocked by Guardrails")