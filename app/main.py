from fastapi import FastAPI
from app.pipeline.orchestrator import analyze_email
from app.metrics import increment_metric, get_metrics
import logging

# Configuração básica do logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger("mailops-ai")

app = FastAPI(title="MailOps AI")


@app.post("/analyze")
def analyze(payload: dict):
    text = payload.get("text", "")

    # Chamando sua função que processa o texto
    result = analyze_email(text)

    # Incrementa a métrica de categoria
    increment_metric(result["category"])

    # Log dentro do endpoint (aqui o result existe)
    logger.info(
        f"Email analyzed | category={result['category']} "
        f"intent={result.get('intent', 'N/A')} "
        f"source={result.get('source', 'N/A')}"
    )

    return result


@app.get("/metrics")
def metrics():
    return get_metrics()
