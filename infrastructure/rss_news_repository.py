"""
Repositorio RSS para noticias financieras.
Responsabilidad única: obtener artículos desde un feed RSS y mapearlos al dominio.
"""
import logging
from datetime import datetime

import feedparser
from bs4 import BeautifulSoup

from config import DATE_INPUT_FORMAT, DATE_OUTPUT_FORMAT
from domain.models import NewsArticle

logger = logging.getLogger(__name__)


class RSSNewsRepository:
    """
    Obtiene noticias financieras desde un feed RSS.
    Implementa el patrón Repository para aislar la fuente de datos.
    """

    def __init__(self, url: str) -> None:
        self._url = url

    def fetch(self) -> list[NewsArticle]:
        """
        Descarga y parsea el feed RSS.

        Returns:
            Lista de NewsArticle. Vacía si el feed no tiene entradas.
        """
        logger.info("Fetching RSS feed from %s", self._url)
        feed = feedparser.parse(self._url)

        articles = [self._parse_entry(entry) for entry in feed.entries]
        logger.info("Fetched %d articles", len(articles))
        return articles

    # ------------------------------------------------------------------ #
    # Private helpers                                                      #
    # ------------------------------------------------------------------ #

    def _parse_entry(self, entry) -> NewsArticle:
        return NewsArticle(
            title=entry.get("title", ""),
            summary=self._clean_summary(entry.get("summary", "")),
            published=self._parse_date(entry.get("published", "")),
            link=entry.get("link", ""),
        )

    @staticmethod
    def _clean_summary(raw_html: str) -> str:
        """Elimina etiquetas HTML del resumen."""
        return BeautifulSoup(raw_html, "html.parser").get_text() if raw_html else ""

    @staticmethod
    def _parse_date(raw: str) -> str:
        """Normaliza la fecha al formato ISO-like. Devuelve el valor original si falla."""
        if not raw:
            return ""
        try:
            dt = datetime.strptime(raw[:25], DATE_INPUT_FORMAT)
            return dt.strftime(DATE_OUTPUT_FORMAT)
        except ValueError:
            logger.debug("Could not parse date: %s", raw)
            return raw
