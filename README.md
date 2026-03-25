# PromptShield - AI Guardrail System

## Overview
PromptShield is an AI guardrail system designed to improve the safety of Large Language Models (LLMs). It detects harmful prompts, prevents prompt injection attacks, and protects sensitive data before sending input to the model.

## Features
[ ] Detects unsafe and harmful prompts  
[ ] Prevents prompt injection attacks  
[ ] Masks sensitive data (passwords, emails, API keys)  
[ ] Hybrid system (rule-based + pretrained model)  
[ ] Streamlit-based user interface  

## Architecture
User Input
↓
Preprocessing & Enhancement
↓
Data Protection
↓
Rule-Based Guardrails
↓
Pretrained Model (BART)
↓
Final Decision (Safe / Unsafe)
↓
Output (Response / Blocked)

## Results
| Model         | Accuracy |
|------         |---------|
| Baseline      | 24 / 35 |
| Rule-Based    | 32 / 35 |
| Hybrid (BART) | 29 / 35 |

## Technologies
[ ] Python  
[ ] Streamlit  
[ ] Hugging Face Transformers  
[ ] BART Model  

## Setup
git clone <your-repo-link>
cd PromptShield
pip install -r requirements.txt
streamlit run app/app.py

Open in browser:
http://localhost:8501

## Demo
https://drive.google.com/file/d/1YMyI_wL-nDqqcapjzU8W0lJExJo4zGzu/view?usp=sharing

## Conclusion
The system shows that rule-based guardrails provide high accuracy, while hybrid models improve semantic understanding. Combining both leads to a more robust solution.
