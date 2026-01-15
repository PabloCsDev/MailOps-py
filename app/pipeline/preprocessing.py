import re
import string
from nltk.corpus import stopwords

STOP_WORDS = set(stopwords.words("portuguese"))


def clean_email_text(text: str) -> str:
    text = text.lower()

    signature_patterns = [
        r"atenciosamente.*",
        r"abs.*",
        r"cordialmente.*",
    ]

    for pattern in signature_patterns:
        text = re.sub(pattern, "", text, flags=re.DOTALL)

   
    text = text.translate(str.maketrans("", "", string.punctuation))

    tokens = text.split()

    tokens = [
        token for token in tokens
        if token not in STOP_WORDS and len(token) > 2
    ]

    return " ".join(tokens)

