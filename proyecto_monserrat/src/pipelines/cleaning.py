import pandas as pd
import os

class MonserratCleaning:
    def __init__(self):
        self.raw_path = "proyecto_monserrat/data/01_raw"
        self.intermediate_path = "proyecto_monserrat/data/02_intermediate"
        
    def process_and_merge(self):
        print("Iniciando procesamiento de datos...")
        
        csv_path = os.path.join(self.raw_path, "macro_chile_2014_2024.csv")
        
        # Leemos el archivo sin asumir nombres de columnas (header=None)
        # para limpiar manualmente la basura de yfinance
        df_raw = pd.read_csv(csv_path, header=None)
        
        # 1. Identificar datos económicos
        # La fecha siempre está en la columna 0. Intentamos convertirla.
        df_raw[0] = pd.to_datetime(df_raw[0], errors='coerce')
        
        # Eliminamos las filas que no tengan una fecha válida (las cabeceras de texto)
        df_clean = df_raw.dropna(subset=[0]).copy()
        
        # Convertimos el resto de columnas a números. 
        # En yfinance: 0=Date, 1=Open, 2=High, 3=Low, 4=Close, 5=Adj Close
        for col in df_clean.columns[1:]:
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
        
        # Seleccionamos la columna 5 (Adj Close) o la 4 (Close) como respaldo
        price_col_idx = 5 if df_clean.shape[1] > 5 else 4
        eco_series = df_clean.set_index(0)[price_col_idx]
        
        # 2. Resamplear a Trimestral (QE)
        eco_quarterly = eco_series.resample('QE').mean().reset_index()
        eco_quarterly.columns = ['fecha', 'indice_economico_avg']
        
        print("Datos económicos normalizados por posición.")

        # 3. Cargar datos de delitos (Trimestrales)
        crime_path = os.path.join(self.raw_path, "reportes_delictuales_2014_2024.csv")
        crime_df = pd.read_csv(crime_path)
        crime_df['fecha'] = pd.to_datetime(crime_df['fecha'])
        
        # 4. Unión de ambos datasets
        merged_df = pd.merge(crime_df, eco_quarterly, on='fecha', how='inner')
        
        # 5. Feature Engineering: Ratio de impacto
        merged_df['ratio_impacto'] = (
            merged_df['monto_estimado_usd'] / merged_df['indice_economico_avg']
        ).round(2)
        
        # 6. Guardar resultado
        output_file = os.path.join(self.intermediate_path, "dataset_unificado_2014_2024.csv")
        merged_df.to_csv(output_file, index=False)
        
        print(f"Dataset unificado creado con éxito: {output_file}")
        print(f"Registros finales procesados: {len(merged_df)}")

if __name__ == "__main__":
    cleaner = MonserratCleaning()
    cleaner.process_and_merge()