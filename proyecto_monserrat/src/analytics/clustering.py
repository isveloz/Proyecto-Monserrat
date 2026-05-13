import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

class MonserratClustering:
    def __init__(self):
        self.data_path = "proyecto_monserrat/data/02_intermediate/dataset_unificado_2014_2024.csv"
        self.output_dir = "proyecto_monserrat/data/05_model_output"
        self.features = ['monto_estimado_usd', 'indice_economico_avg', 'ratio_impacto']

    def run_clustering(self, n_clusters=3):
        if not os.path.exists(self.data_path):
            print("Error: Dataset no encontrado.")
            return

        # 1. Carga y preparación
        df = pd.read_csv(self.data_path)
        x = df[self.features]

        # 2. Escalado de datos (Vital para K-Means)
        scaler = StandardScaler()
        x_scaled = scaler.fit_transform(x)

        # 3. Aplicación de K-Means
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        df['cluster_id'] = kmeans.fit_predict(x_scaled)

        # 4. Reducción de dimensionalidad (PCA) para visualización
        pca = PCA(n_components=2)
        pca_components = pca.fit_transform(x_scaled)
        df['pca_1'] = pca_components[:, 0]
        df['pca_2'] = pca_components[:, 1]

        self._save_results(df)
        self._plot_clusters(df)

    def _save_results(self, df):
        output_file = os.path.join(self.output_dir, "segmentacion_clusters.csv")
        df.to_csv(output_file, index=False)
        print(f"Dataset segmentado guardado en: {output_file}")

    def _plot_clusters(self, df):
        plt.figure(figsize=(10, 6))
        sns.set_style("darkgrid")
        
        # Visualización de los clústeres mediante las componentes principales
        scatter = plt.scatter(
            df['pca_1'], 
            df['pca_2'], 
            c=df['cluster_id'], 
            cmap='viridis', 
            s=100, 
            alpha=0.8,
            edgecolors='white'
        )
        
        plt.title("Proyecto Monserrat: Segmentación por Comportamiento Financiero (PCA)", fontsize=13)
        plt.xlabel("Componente Principal 1 (Varianza)")
        plt.ylabel("Componente Principal 2 (Varianza)")
        
        output_img = os.path.join(self.output_dir, "visualizacion_clusters.png")
        plt.savefig(output_img, dpi=300)
        print(f"Gráfico de clústeres generado: {output_img}")

if __name__ == "__main__":
    model = MonserratClustering()
    model.run_clustering(n_clusters=4)