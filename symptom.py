import ollama


def rule_based_symptom(symptom):

    s = symptom.lower()

    if "back pain" in s:

        return """
Back Pain Advice

• Apply hot compress
• Avoid long sitting hours
• Gentle stretching
• Yoga: Bhujangasana
"""

    if "red eyes" in s or "eye pain" in s:

        return """
Eye Pain / Redness

• Wash eyes with clean water
• Avoid rubbing eyes
• Reduce screen brightness
"""

    if "cold" in s or "runny nose" in s:

        return """
Cold Advice

• Drink warm liquids
• Steam inhalation
• Proper rest
"""

    return "No rule-based advice available."


def ai_symptom_explanation(symptom):

    prompt = f"""
Explain this symptom in simple language.

Include:
• Possible causes
• Home remedies
• When to see doctor

Symptom: {symptom}
"""

    try:

        response = ollama.chat(
            model="phi",
            messages=[{"role": "user", "content": prompt}]
        )

        return response["message"]["content"]

    except Exception:

        return f"""
General Advice

The symptom "{symptom}" may have multiple causes.

Basic suggestions:
• Stay hydrated
• Rest properly
• Monitor symptoms

If symptoms persist or worsen, consult a healthcare professional.
"""