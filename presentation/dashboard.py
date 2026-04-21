"""
Componentes de Streamlit del dashboard.
Cada función recibe los datos que necesita como parámetro (sin estado global),
lo que las hace componibles, testeables y fáciles de leer.
"""
import pandas as pd
import streamlit as st

from config import DEFAULT_RSS_URL, DISPLAY_COLUMNS
from presentation.charts import build_bar_chart, build_pie_chart, compute_sentiment_counts
from presentation.styles import color_sentiment_cell


def render_sidebar() -> tuple[str, bool]:
    """
    Renderiza el sidebar con las opciones de configuración.

    Returns:
        Tupla (rss_url, triggered) donde triggered es True cuando el usuario
        presiona el botón de análisis.
    """
    st.sidebar.header("Opciones")
    rss_url: str = st.sidebar.text_input("Fuente RSS:", DEFAULT_RSS_URL)
    triggered: bool = st.sidebar.button("Extraer y Analizar Noticias")
    return rss_url, triggered


def render_metrics(df: pd.DataFrame) -> None:
    """
    Muestra las métricas de resumen (noticias positivas, neutras, negativas).

    Args:
        df: DataFrame con columna 'Sentiment'.
    """
    st.subheader("Resumen de Tendencias")
    col1, col2, col3 = st.columns(3)

    col1.metric("Noticias Positivas 🟢", _count_sentiment(df, "positive"))
    col2.metric("Noticias Neutras ⚪", _count_sentiment(df, "neutral"))
    col3.metric("Noticias Negativas 🔴", _count_sentiment(df, "negative"))


def render_charts(df: pd.DataFrame) -> None:
    """
    Muestra el gráfico de torta y el de barras lado a lado.

    Args:
        df: DataFrame con columna 'Sentiment'.
    """
    st.subheader("Visualización de Sentimiento")
    sentiment_counts = compute_sentiment_counts(df)

    col_pie, col_bar = st.columns(2)
    with col_pie:
        st.plotly_chart(build_pie_chart(sentiment_counts), width='stretch')
    with col_bar:
        st.plotly_chart(build_bar_chart(sentiment_counts), width='stretch')


def render_table(df: pd.DataFrame) -> None:
    """
    Muestra la tabla de titulares con celdas de sentimiento coloreadas.

    Args:
        df: DataFrame completo con las columnas de DISPLAY_COLUMNS.
    """
    st.subheader("Titulares Recientes Analizados")
    df_display = df[DISPLAY_COLUMNS]
    styler = df_display.style
    # pandas >= 2.1 introdujo .map(); versiones anteriores usan .applymap()
    apply = styler.map if hasattr(styler, "map") else styler.applymap
    styled = apply(color_sentiment_cell, subset=["Sentiment"])
    st.dataframe(styled, width="stretch", hide_index=True)


# ------------------------------------------------------------------ #
# Private helpers                                                      #
# ------------------------------------------------------------------ #

def _count_sentiment(df: pd.DataFrame, label: str) -> int:
    return int((df["Sentiment"] == label).sum())
