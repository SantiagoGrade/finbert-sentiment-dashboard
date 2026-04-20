<h1 align="center">📈 FinBERT Financial News Sentiment Dashboard</h1>

<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/HuggingFace-F9AB00?style=for-the-badge&logo=huggingface&logoColor=white"/>
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
</div>

<p align="center">
 Una herramienta inteligente de análisis cuantitativo y web scraping automátizado para clasificar noticias financieras en tiempo real como <b>Positivas, Negativas o Neutras</b> utilizando el modelo de NLP especializado <strong>ProsusAI/finbert</strong>.
</p>

## ✨ Características Principales
- 🕸️ **Scraping en Tiempo Real**: Obtiene continuamente los titulares económicos más frescos utilizando RSS Feeds (por defecto Yahoo Finance).
- 🧠 **Procesamiento de Lenguaje Natural (NLP)**: Utiliza **FinBERT**, un modelo LLM masivo entrenado en la literatura financiera, para evitar sesgos comunes de modelos genéricos.
- 📊 **Panel Interactivo (Dashboard)**: Interfaz gráfica limpia, moderna y responsiva.
- 📉 **Visualización de Tendencias**: Creación automática de gráficos estadísticos (Pastel y Barras) impulsada por Plotly para resumir la percepción del mercado de un vistazo.

---

## 🚀 Pre-requisitos
Asegúrate de contar con Python 3.8+ instalado en tu máquina.

## 🛠️ Instalación y Configuración Local

**1. Clonar el repositorio**
```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
```

**2. Crear un entorno virtual**
Es una muy buena práctica usar un entorno virtual para no contaminar tus librerías base.
```bash
python -m venv venv

# En Windows:
.\venv\Scripts\activate
# En Mac/Linux:
source venv/bin/activate
```

**3. Instalar las dependencias**
```bash
pip install -r requirements.txt
```

**4. Ejecutar la Aplicación**
```bash
streamlit run app.py
```
> Dirígete a http://localhost:8501 en tu navegador web.

---

## 📸 Demostración
*(Si puedes, toma una captura de pantalla de tu Dashboard cuando lo corras en localhost, guarda la imagen con el nombre `dashboard_preview.png` en esta mismca carpeta y borra este comentario de acá.)*

![Vista Previa](dashboard_preview.png)

## 🤝 Contribuciones
¡Las contribuciones, problemas y peticiones son bienvenidos! Siéntete libre de revisar la [página de issues](https://github.com/TU_USUARIO/TU_REPOSITORIO/issues).

## 📝 Licencia
Este proyecto está bajo la licencia MIT.
