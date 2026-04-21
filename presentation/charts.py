"""
Funciones puras para construir gráficos Plotly.
No conocen Streamlit; devuelven objetos go.Figure listos para renderizar.
"""
import plotly.express as px
import pandas as pd

from config import SENTIMENT_COLORS


def build_pie_chart(sentiment_counts: pd.DataFrame) -> px.pie:
    """
    Construye un gráfico de torta con la distribución de sentimientos.

    Args:
        sentiment_counts: DataFrame con columnas ['Sentiment', 'Count'].

    Returns:
        Figura Plotly.
    """
    return px.pie(
        sentiment_counts,
        values="Count",
        names="Sentiment",
        title="Distribución Total del Sentimiento",
        color="Sentiment",
        color_discrete_map=SENTIMENT_COLORS,
    )


def build_bar_chart(sentiment_counts: pd.DataFrame) -> px.bar:
    """
    Construye un gráfico de barras con el conteo por categoría de sentimiento.

    Args:
        sentiment_counts: DataFrame con columnas ['Sentiment', 'Count'].

    Returns:
        Figura Plotly.
    """
    return px.bar(
        sentiment_counts,
        x="Sentiment",
        y="Count",
        title="Cantidad de Noticias por Categoría",
        color="Sentiment",
        color_discrete_map=SENTIMENT_COLORS,
    )


def compute_sentiment_counts(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa el DataFrame por sentimiento y retorna los conteos.

    Args:
        df: DataFrame con columna 'Sentiment'.

    Returns:
        DataFrame con columnas ['Sentiment', 'Count'].
    """
    counts = df["Sentiment"].value_counts().reset_index()
    counts.columns = ["Sentiment", "Count"]
    return counts
