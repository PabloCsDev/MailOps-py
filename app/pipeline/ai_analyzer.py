def analyze_with_ai(email_text: str) -> dict:

    if "erro" in email_text or "acessar" in email_text:
        return {
            "category": "Produtivo",
            "intent": "Suporte Técnico",
            "confidence": 0.92,
            "explanation": "O email descreve uma dificuldade técnica no sistema."
        }

    if "status" in email_text or "andamento" in email_text:
        return {
            "category": "Produtivo",
            "intent": "Status de Solicitação",
            "confidence": 0.88,
            "explanation": "O email solicita atualização sobre uma requisição."
        }

    return {
        "category": "Improdutivo",
        "intent": "Social",
        "confidence": 0.75,
        "explanation": "O conteúdo é social ou não acionável."
    }

