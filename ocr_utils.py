import pytesseract
import json
import ollama

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text(image):

    text = pytesseract.image_to_string(image)

    return text


def parse_medicines_with_llm(text):

    prompt = f"""
Extract medicine names and salts from this prescription.

Return STRICT JSON format:

{{
"medicines":[
{{"name":"medicine","salt":"salt"}}
]
}}

Prescription text:
{text}
"""

    try:

        response = ollama.chat(
            model="phi",
            messages=[{"role": "user", "content": prompt}]
        )

        data = json.loads(response["message"]["content"])

        return data

    except Exception:

        return {"medicines": []}