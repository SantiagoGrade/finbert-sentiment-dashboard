"""
Configuración central del proyecto.
Todos los valores hardcodeados viven aquí para facilitar su mantenimiento.
"""

DEFAULT_RSS_URL: str = "https://finance.yahoo.com/news/rssindex"

SENTIMENT_COLORS: dict[str, str] = {
    "positive": "#00CC96",
    "neutral": "#636EFA",
    "negative": "#EF553B",
}

DISPLAY_COLUMNS: list[str] = ["Published", "Title", "Sentiment", "Confidence", "Link"]

MAX_TEXT_LENGTH: int = 512  # Límite de tokens de BERT
FINBERT_MODEL: str = "ProsusAI/finbert"
DATE_INPUT_FORMAT: str = "%a, %d %b %Y %H:%M:%S"
DATE_OUTPUT_FORMAT: str = "%Y-%m-%d %H:%M:%S"
