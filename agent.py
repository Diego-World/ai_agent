import os
import openai
from dotenv import load_dotenv

openai.api_key = os.getenv("OPENAI_API_KEY")

def analyze_text(text):
    prompt = f"""
You are an AI agent specialized in text analysis.

Tasks:
1. Identify the main theme
2. Extract key points
3. Generate a clear summary

Output in two sections:
- Portuguese
- English

Text:
{text}
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini-2024-07-18",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
