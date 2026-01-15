from typing import Tuple

INTENT_KEYWORDS = {
    "Suporte Técnico": [
        "erro", "problema", "falha", "acessar", "acesso", "bug", "sistema"
    ],
    "Status de Solicitação": [
        "status", "andamento", "prazo", "retorno", "resposta"
    ],
    "Financeiro": [
        "pagamento", "cobrança", "fatura", "boleto", "valor"
    ],
    "Social": [
        "parabéns", "feliz", "obrigado", "agradeço", "bom dia"
    ]
}


def classify_email(cleaned_text: str) -> Tuple[str, str, str]:
    """
    Classifica o email com base em regras simples e explicáveis.
    Retorna: categoria, intenção, explicação
    """
    tokens = cleaned_text.split()

    matched_intents = []

    for intent, keywords in INTENT_KEYWORDS.items():
        for word in keywords:
            if word in tokens:
                matched_intents.append(intent)
                break

    if matched_intents:
        intent = matched_intents[0]
    else:
        intent = "Outro"

    # Define categoria
    if intent in ["Social"]:
        category = "Improdutivo"
        explanation = "O email contém apenas linguagem social ou de cortesia."
    else:
        category = "Produtivo"
        explanation = f"O email contém termos relacionados à intenção '{intent}'."

    return category, intent, explanation

