"""
Helpers de estilo para la capa de presentación.
Centraliza el formateo visual de celdas del DataFrame.
"""
from config import SENTIMENT_COLORS


def color_sentiment_cell(value: str) -> str:
    """
    Retorna el estilo CSS para una celda según su valor de sentimiento.

    Args:
        value: Etiqueta de sentimiento ('positive', 'neutral', 'negative').

    Returns:
        String CSS compatible con pandas Styler.
    """
    color = SENTIMENT_COLORS.get(value, "#FFFFFF")
    return f"color: {color}; font-weight: bold;"
