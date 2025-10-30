# 📝 Analizador de CSV con IA

Este proyecto permite **subir un archivo CSV** y realizar preguntas en lenguaje natural sobre sus datos usando **LangChain**, **Google AI (Gemini)** y **Streamlit**.  

La aplicación crea un **agente de Pandas** que interpreta los datos y responde consultas directamente sobre el contenido del CSV.

---

## 🚀 Características

- Carga de archivos CSV desde la interfaz de Streamlit.  
- Análisis y consultas sobre los datos usando IA.  
- Soporte para preguntas en lenguaje natural.  
- Configuración sencilla de la API Key de GoogleAI desde la interfaz.  
- Retorna información básica del dataset (columnas, filas, valores nulos, etc.).  

---
![alt text](image.png)

## 🛠️ Requisitos

- Python 3.10+
- Dependencias:
  - `langchain`
  - `langchain_experimental`
  - `pandas`
  - `streamlit`
  - `python-dotenv`

Instalación de dependencias:

```bash
pip install -r requirements.txt


streamlit run app.py


Uso

Ingresa tu GoogleAI API Key en el panel lateral.

Sube un archivo CSV.

Realiza preguntas en lenguaje natural como:

"¿Cuál es el promedio de la columna ventas?"

"Dame las 5 filas con mayor valor en ingresos."

Pregunta en la app:
👉 "¿Cuál es el producto más vendido?"

