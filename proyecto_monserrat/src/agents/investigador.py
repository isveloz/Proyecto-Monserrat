import pandas as pd
import os
import time
from google import genai
from dotenv import load_dotenv

base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(os.path.join(base_dir, ".env"))

class MonserratAgent:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key=api_key)
        self.model_id = "gemini-2.5-flash" # El modelo que nos funcionó con éxito
        
        # Rutas de entrada y salida
        self.cluster_data_path = os.path.join(base_dir, "data/05_model_output/segmentacion_clusters.csv")
        self.output_path = os.path.join(base_dir, "data/05_model_output/informe_final_monserrat.txt")

    def run_final_investigation(self):
        print(f"Analizando perfiles de clústeres con {self.model_id}...")
        
        if not os.path.exists(self.cluster_data_path):
            print("Error: No se encontró el archivo de segmentación.")
            return

        # Cargar datos segmentados
        df = pd.read_csv(self.cluster_data_path)
        
        # Generar perfil estadístico por clúster
        features = ['monto_estimado_usd', 'indice_economico_avg', 'ratio_impacto']
        perfil_clusters = df.groupby('cluster_id')[features].mean().round(2).to_string()
        
        # Identificar delitos predominantes por clúster
        predominantes = df.groupby('cluster_id')['tipo_delito'].agg(lambda x: x.mode()[0]).to_string()

        prompt = f"""
        Eres el Investigador Jefe del Proyecto Monserrat. Has ejecutado un modelo K-Means y estos son los resultados:

        PERFIL ESTADÍSTICO DE CLÚSTERES (Promedios):
        {perfil_clusters}

        DELITO PREDOMINANTE POR CLÚSTER:
        {predominantes}

        TAREA FORENSE:
        1. Asigna un NOMBRE CLAVE a cada clúster (ej. 'Infiltración Corporativa', 'Lavado de Supervivencia').
        2. Explica la relación entre la economía formal y el éxito de cada clúster.
        3. Identifica cuál de estos grupos representa la mayor amenaza de TRANSMUTACIÓN para el sistema financiero en 2026.
        
        Responde con un tono de reporte confidencial de inteligencia.
        """

        try:
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=prompt
            )
            
            with open(self.output_path, "w", encoding="utf-8") as f:
                f.write("REPORTE DE INTELIGENCIA ESTRATÉGICA - MONSERRAT\n")
                f.write("="*50 + "\n")
                f.write(response.text)
            
            print(f"Informe final consolidado en: {self.output_path}")

        except Exception as e:
            print(f"Error en la generación final: {e}")

if __name__ == "__main__":
    MonserratAgent().run_final_investigation()