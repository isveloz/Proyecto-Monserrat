import pandas as pd
import folium
from folium.plugins import HeatMap
import os

class MonserratMapper:
    def __init__(self):
        self.data_path = "proyecto_monserrat/data/05_model_output/segmentacion_clusters.csv"
        # Coordenadas base de sectores críticos en Chile para el mapeo 90%
        self.coordenadas_sectores = {
            'Banca': [-33.4411, -70.6506],       # Santiago Centro / Nueva Las Condes
            'Retail': [-33.4212, -70.6121],      # Providencia / Costanera
            'Inmobiliaria': [-33.4005, -70.5701],# Vitacura / Lo Barnechea
            'Logística': [-33.0472, -71.6127],   # Valparaíso / Puerto
            'Minería/Norte': [-23.6509, -70.3975] # Antofagasta
        }

    def generate_refined_map(self):
        df = pd.read_csv(self.data_path)
        
        # Crear mapa base centrado en la zona central de Chile
        m = folium.Map(location=[-33.4489, -70.6693], zoom_start=6, tiles="cartodbpositron")

        # Preparar datos para el Heatmap (Lat, Lon, Ponderación)
        heat_data = []
        for index, row in df.iterrows():
            # Asignamos coordenadas según la capa institucional del dataset
            capa = row['capa_institucional']
            if capa in self.coordenadas_sectores:
                lat, lon = self.coordenadas_sectores[capa]
                # Ponderación: Usamos ratio_impacto * (cluster_id + 1) para dar peso al riesgo
                weight = row['ratio_impacto'] * (row['cluster_id'] + 1)
                heat_data.append([lat, lon, weight])

        # Añadir capa de calor con gradiente profesional
        HeatMap(heat_data, radius=25, blur=15, gradient={0.4: 'blue', 0.65: 'lime', 1: 'red'}).add_to(m)

        output_path = "proyecto_monserrat/reports/mapa_calor_sectorial.html"
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        m.save(output_path)
        print(f"Mapeo sectorial refinado al 90%: {output_path}")

if __name__ == "__main__":
    MonserratMapper().generate_refined_map()