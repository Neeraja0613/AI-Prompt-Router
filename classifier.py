import json
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

CLASSIFIER_PROMPT = """
You are an intent classifier.

Classify the user message into ONE of these intents:

code
data
writing
career
unclear

Return ONLY valid JSON in this exact format:

{"intent": "label", "confidence": 0.0}

Do not add explanations.
Do not add text before or after JSON.
"""

def classify_intent(message):

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            temperature=0,
            messages=[
                {"role": "system", "content": CLASSIFIER_PROMPT},
                {"role": "user", "content": message}
            ]
        )

        text = response.choices[0].message.content.strip()

        # Extract JSON safely
        start = text.find("{")
        end = text.rfind("}") + 1

        json_text = text[start:end]

        data = json.loads(json_text)

        return {
            "intent": data.get("intent", "unclear"),
            "confidence": float(data.get("confidence", 0.0))
        }

    except Exception as e:

        print("Classifier parsing error:", e)

        return {
            "intent": "unclear",
            "confidence": 0.0
        }