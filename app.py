import streamlit as st
import pandas as pd
import plotly.express as px
from scraper import fetch_financial_news
from sentiment_analyzer import FinBERTSentimentAnalyzer

st.set_page_config(page_title="Financial News Sentiment Dashboard", layout="wide", page_icon="📈")

@st.cache_resource
def load_analyzer():
    return FinBERTSentimentAnalyzer()

def main():
    st.title("📈 Análisis de Sentimiento de Noticias Financieras")
    st.markdown("Este panel extrae automáticamente titulares financieros vía RSS, evalúa su polaridad utilizando **FinBERT**, y presenta los resultados visualmente.")
    
    st.sidebar.header("Opciones")
    rss_feed = st.sidebar.text_input("Fuente RSS:", "https://finance.yahoo.com/news/rssindex")
    
    if st.sidebar.button("Extraer y Analizar Noticias"):
        with st.spinner("Descargando noticias y cargando FinBERT (esto puede tardar unos segundos)..."):
            # 1. Fetch
            df = fetch_financial_news(rss_feed)
            
            if df.empty:
                st.error("No se pudieron extraer noticias. Intenta con otra URL RSS.")
                return
                
            # 2. Analyze
            analyzer = load_analyzer()
            df['TextToAnalyze'] = df['Title'] + ". " + df['Summary']
            df = analyzer.analyze_dataframe(df, 'TextToAnalyze')
            
            # Clean up display dataframe
            df_display = df[['Published', 'Title', 'Sentiment', 'Confidence', 'Link']]
            
            # Show Metrics
            st.subheader("Resumen de Tendencias")
            col1, col2, col3 = st.columns(3)
            pos_count = len(df[df['Sentiment'] == 'positive'])
            neu_count = len(df[df['Sentiment'] == 'neutral'])
            neg_count = len(df[df['Sentiment'] == 'negative'])
            
            col1.metric("Noticias Positivas 🟢", pos_count)
            col2.metric("Noticias Neutras ⚪", neu_count)
            col3.metric("Noticias Negativas 🔴", neg_count)
            
            # Charts
            st.subheader("Visualización de Sentimiento")
            chart_col1, chart_col2 = st.columns(2)
            
            with chart_col1:
                # Pie Chart
                sentiment_counts = df['Sentiment'].value_counts().reset_index()
                sentiment_counts.columns = ['Sentiment', 'Count']
                
                color_discrete_map = {
                    'positive': '#00CC96',
                    'neutral': '#636EFA',
                    'negative': '#EF553B'
                }
                
                fig_pie = px.pie(sentiment_counts, values='Count', names='Sentiment',
                                 title="Distribución Total del Sentimiento",
                                 color='Sentiment', color_discrete_map=color_discrete_map)
                st.plotly_chart(fig_pie, use_container_width=True)
                
            with chart_col2:
                # Bar Chart
                fig_bar = px.bar(sentiment_counts, x='Sentiment', y='Count',
                                 title="Cantidad de Noticias por Categoría",
                                 color='Sentiment', color_discrete_map=color_discrete_map)
                st.plotly_chart(fig_bar, use_container_width=True)
            
            # Detailed Data
            st.subheader("Titulares Recientes Analizados")
            
            def color_sentiment(val):
                color = '#00CC96' if val == 'positive' else '#EF553B' if val == 'negative' else '#636EFA'
                return f'color: {color}; font-weight: bold;'
            
            styled_df = df_display.style.map(color_sentiment, subset=['Sentiment'])
            st.dataframe(styled_df, use_container_width=True, hide_index=True)

if __name__ == '__main__':
    main()
