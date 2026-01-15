from app.pipeline.classifier import classify_email
from app.pipeline.ai_analyzer import analyze_with_ai


def analyze_email_intelligently(cleaned_text: str) -> dict:
    """
    Decide entre regras e IA.
    """
    category, intent, explanation = classify_email(cleaned_text)
    
    if intent != "Outro":
        return {
            "source": "rules",
            "category": category,
            "intent": intent,
            "confidence": 0.85,
            "explanation": explanation
        }

    ai_result = analyze_with_ai(cleaned_text)
    ai_result["source"] = "ai"

    return ai_result
