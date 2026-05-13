import yfinance as yf
import pandas as pd
import numpy as np
import os

class MonserratIngestion:
    def __init__(self):
        self.raw_path = "proyecto_monserrat/data/01_raw"
        self.start_date = "2014-01-01"
        self.end_date = "2024-12-31"

    def get_economic_data(self):
        """Descarga datos de ECH (MSCI Chile) como proxy económico fiable."""
        print("Obteniendo datos económicos de ECH (Proxy Chile 2014-2024)...")
        # Usamos ECH que es más estable que ^IPSA en la API de Yahoo
        data = yf.download("ECH", start=self.start_date, end=self.end_date, interval="1mo")
        
        if data.empty:
            print("Error: No se obtuvieron datos. Verificando conexión...")
            return

        file_path = os.path.join(self.raw_path, "macro_chile_2014_2024.csv")
        data.to_csv(file_path)
        print(f"Datos económicos guardados en: {file_path}")

    def create_mock_crime_reports(self):
        """Genera reportes de criminalidad sintéticos corregidos para versiones nuevas de Pandas."""
        print("Generando base de datos de reportes criminales...")
        
        # 'QE' es el nuevo estándar para Quarter End en Pandas 2.2.0+
        fechas = pd.date_range(start=self.start_date, end=self.end_date, freq="QE")
        n_registros = len(fechas)

        data = {
            "fecha": fechas,
            "tipo_delito": np.random.choice(["Robo", "Contrabando", "Tráfico", "Lavado"], n_registros),
            "monto_estimado_usd": np.random.randint(50000, 5000000, n_registros),
            "capa_institucional": np.random.choice(["Inmobiliaria", "Retail", "Banca", "Servicios"], n_registros),
            "descripcion": [
                "Flujo irregular detectado.",
                "Transmutación de activos.",
                "Infiltración logística.",
                "Estratificación financiera."
            ] * (n_registros // 4 + 1)
        }
        
        # Ajustamos el tamaño exacto de la descripción al número de registros
        data["descripcion"] = data["descripcion"][:n_registros]
        
        df = pd.DataFrame(data)
        file_path = os.path.join(self.raw_path, "reportes_delictuales_2014_2024.csv")
        df.to_csv(file_path, index=False)
        print(f"Reportes delictuales guardados en: {file_path}")

if __name__ == "__main__":
    ingestor = MonserratIngestion()
    ingestor.get_economic_data()
    ingestor.create_mock_crime_reports()