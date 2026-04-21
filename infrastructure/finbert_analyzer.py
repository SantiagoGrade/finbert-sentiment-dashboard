"""
Analizador de sentimiento basado en FinBERT.
Responsabilidad única: convertir textos en SentimentResult.
No conoce pandas ni Streamlit.
"""
import logging

import torch
from transformers import pipeline

from config import FINBERT_MODEL, MAX_TEXT_LENGTH
from domain.models import SentimentResult

logger = logging.getLogger(__name__)


class FinBERTAnalyzer:
    """
    Wrapper sobre el pipeline de HuggingFace para análisis de sentimiento financiero.
    Devuelve objetos de dominio (SentimentResult) en lugar de dicts crudos.
    """

    def __init__(self) -> None:
        device = 0 if torch.cuda.is_available() else -1
        logger.info("Loading FinBERT model '%s' on device %d", FINBERT_MODEL, device)
        self._pipeline = pipeline(
            "sentiment-analysis",
            model=FINBERT_MODEL,
            device=device,
        )

    def analyze(self, texts: list[str]) -> list[SentimentResult]:
        """
        Analiza una lista de textos y devuelve un SentimentResult por texto.

        Args:
            texts: Lista de cadenas a analizar.

        Returns:
            Lista de SentimentResult en el mismo orden que la entrada.
        """
        if not texts:
            return []

        truncated = [t[:MAX_TEXT_LENGTH] for t in texts]
        raw_results = self._pipeline(truncated)

        return [
            SentimentResult(label=r["label"], score=r["score"])
            for r in raw_results
        ]
