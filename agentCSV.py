from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import pandas as pd
import os
from langchain_experimental.agents import create_pandas_dataframe_agent


class AgentCSV:
    def __init__(self):
        """
        Inicializa el sistema de Q&A para archivos CSV
        
        Args:
            Google_api_key: Tu clave de API de OpenAI
            model_name: Modelo a usar (gemini-2.5-flash)
        """
        load_dotenv()

        try:
        
            self.llm = init_chat_model("gemini-2.5-flash",
                                    model_provider="google_genai",
                                    api_key= os.getenv("GOOGLE_API_KEY"))
        except Exception as e:
            print(f" No se pudo inicializar el modelo: {e}")
                                  
        self.agent = None
        self.df = None
        
    def load_csv(self, file_path: str, encoding: str = 'utf-8'):
        """
        Carga el archivo CSV y crea el agente
        
        Args:
            file_path: Ruta al archivo CSV
            encoding: Codificación del archivo (utf-8, latin-1, etc.)
        """
        try:
            # Cargar el CSV
            self.df = pd.read_csv(file_path, encoding=encoding)
            print(f"✓ CSV cargado exitosamente: {len(self.df)} filas, {len(self.df.columns)} columnas")
            print(f"Columnas: {list(self.df.columns)}")
            
            # Crear el agente pandas
            self.agent = create_pandas_dataframe_agent(
                llm=self.llm,
                df=self.df,
                #agent_type=AgentType.OPENAI_FUNCTIONS,
                verbose=True,
                allow_dangerous_code=True, 
                return_intermediate_steps=True
            )
            
            return True
            
        except Exception as e:
            print(f"Error al cargar el CSV: {str(e)}")
            return False
    
    def ask_question(self, question: str):
        """
        Hace una pregunta sobre los datos del CSV
        
        Args:
            question: Pregunta en lenguaje natural
            
        Returns:
            Respuesta del modelo
        """
        if self.agent is None:
            return "Error: Primero debes cargar un archivo CSV usando load_csv()"
        
        try:
            response = self.agent.invoke({"input": question})
            return response["output"]
        except Exception as e:
            return f"Error al procesar la pregunta: {str(e)}"
    
    def get_data_info(self):
        """
        Obtiene información básica sobre los datos
        """
        if self.df is None:
            return "No hay datos cargados"
        
        info = {
            "filas": len(self.df),
            "columnas": len(self.df.columns),
            "nombres_columnas": list(self.df.columns),
            "tipos_datos": dict(self.df.dtypes),
            "valores_nulos": dict(self.df.isnull().sum()),
            "primeras_filas": self.df.head().to_dict('records')
        }
        return info