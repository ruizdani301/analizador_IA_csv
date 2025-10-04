import streamlit as st
from agentCSV import AgentCSV
import os

qa_system = AgentCSV()

st.title("📝​ Analizador de CSV con IA")

uploaded_file = st.file_uploader("Sube tu archivo CSV", type="csv")

with st.sidebar:
        st.header("⚙️ Configuración")
        
        # IngresarAPI Key
        api_key = st.text_input(
            "🔑 GoogleAI API Key",
            type="password",
            help="Ingresa tu API key de Google para habilitar las preguntas con IA"
        )
        
        
        
        # Configurar LLM si se proporciona API key
        try:
            if api_key:
                os.environ["GOOGLE_API_KEY"] = api_key
                st.success("✅ API configurada correctamente")
            else:
                st.info("Interfaz lista, pero el api key de google no fue cargado aún.")
        except Exception as e:
            st.error(f"No se pudo configurar el modelo: {e}")
            st.stop()

if uploaded_file:
    
    # Procesar archivo
    if qa_system.load_csv(uploaded_file):
        st.success("¡Archivo cargado exitosamente!")
        # Hacer pregunta
        question = st.text_input("Haz tu pregunta sobre los datos:")
            
        if st.button("Analizar"):
            with st.spinner("Analizando..."):
                answer = qa_system.ask_question(question)
                st.write("**Respuesta:**", answer)
