"""
Entry point del dashboard de análisis de sentimiento financiero.
Responsabilidad: configurar la página, cablear las dependencias y orquestar
los componentes de presentación. Sin lógica de negocio ni transformación de datos.
"""
import streamlit as st

from application.sentiment_service import SentimentService
from infrastructure.finbert_analyzer import FinBERTAnalyzer
from infrastructure.rss_news_repository import RSSNewsRepository
from presentation.dashboard import (
    render_charts,
    render_metrics,
    render_sidebar,
    render_table,
)

st.set_page_config(
    page_title="Financial News Sentiment Dashboard",
    layout="wide",
    page_icon="📈",
)


@st.cache_resource
def _load_analyzer() -> FinBERTAnalyzer:
    """Carga el modelo FinBERT una sola vez y lo reutiliza entre reruns."""
    return FinBERTAnalyzer()


def main() -> None:
    st.title("📈 Análisis de Sentimiento de Noticias Financieras")
    st.markdown(
        "Este panel extrae automáticamente titulares financieros vía RSS, "
        "evalúa su polaridad utilizando **FinBERT**, y presenta los resultados visualmente."
    )

    rss_url, triggered = render_sidebar()

    if triggered:
        with st.spinner("Descargando noticias y cargando FinBERT (esto puede tardar unos segundos)..."):
            service = SentimentService(
                repository=RSSNewsRepository(url=rss_url),
                analyzer=_load_analyzer(),
            )
            df = service.run()

        if df.empty:
            st.error("No se pudieron extraer noticias. Intenta con otra URL RSS.")
            return

        render_metrics(df)
        render_charts(df)
        render_table(df)


if __name__ == "__main__":
    main()
