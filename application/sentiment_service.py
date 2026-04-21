"""
Servicio de orquestación del análisis de sentimiento.
Es el único lugar que conoce el flujo completo: fetch → analyze → construir DataFrame.
"""
import logging

import pandas as pd

from config import DISPLAY_COLUMNS
from domain.models import NewsArticle, SentimentResult
from infrastructure.finbert_analyzer import FinBERTAnalyzer
from infrastructure.rss_news_repository import RSSNewsRepository

logger = logging.getLogger(__name__)


class SentimentService:
    """
    Orquesta la obtención de noticias y el análisis de sentimiento.
    Depende de abstracciones (repositorio y analizador) siguiendo DIP.
    """

    def __init__(
        self,
        repository: RSSNewsRepository,
        analyzer: FinBERTAnalyzer,
    ) -> None:
        self._repository = repository
        self._analyzer = analyzer

    def run(self) -> pd.DataFrame:
        """
        Ejecuta el pipeline completo y devuelve un DataFrame listo para mostrar.

        Returns:
            DataFrame con columnas: Published, Title, Summary, Link,
            TextToAnalyze, Sentiment, Confidence.
            Vacío si no se encontraron artículos.
        """
        articles: list[NewsArticle] = self._repository.fetch()

        if not articles:
            logger.warning("No articles fetched; returning empty DataFrame.")
            return pd.DataFrame()

        texts = [article.text_to_analyze for article in articles]
        results: list[SentimentResult] = self._analyzer.analyze(texts)

        return self._build_dataframe(articles, results)

    # ------------------------------------------------------------------ #
    # Private helpers                                                      #
    # ------------------------------------------------------------------ #

    @staticmethod
    def _build_dataframe(
        articles: list[NewsArticle],
        results: list[SentimentResult],
    ) -> pd.DataFrame:
        rows = [
            {
                "Published": article.published,
                "Title": article.title,
                "Summary": article.summary,
                "Link": article.link,
                "Sentiment": result.label,
                "Confidence": result.score,
            }
            for article, result in zip(articles, results)
        ]
        return pd.DataFrame(rows)
