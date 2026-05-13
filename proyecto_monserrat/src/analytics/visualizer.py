import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_analytics():
    # Rutas relativas
    data_path = "proyecto_monserrat/data/02_intermediate/dataset_unificado_2014_2024.csv"
    output_img = "proyecto_monserrat/data/05_model_output/grafico_correlacion.png"

    if not os.path.exists(data_path):
        print("Error: No se encontró el dataset unificado para graficar.")
        return

    # Cargar datos
    df = pd.read_csv(data_path)
    df['fecha'] = pd.to_datetime(df['fecha'])

    # Configuración estética
    plt.figure(figsize=(12, 7))
    sns.set_theme(style="darkgrid")

    # Gráfico principal: Relación entre economía y montos
    plot = sns.scatterplot(
        data=df, 
        x='indice_economico_avg', 
        y='monto_estimado_usd', 
        hue='tipo_delito', 
        size='ratio_impacto',
        sizes=(50, 400),
        palette='viridis',
        alpha=0.7
    )

    # Añadir línea de tendencia global
    sns.regplot(
        data=df, 
        x='indice_economico_avg', 
        y='monto_estimado_usd', 
        scatter=False, 
        color='red', 
        label='Tendencia Global'
    )

    plt.title("Proyecto Monserrat: Correlación Economía (ECH) vs. Crimen (2014-2024)", fontsize=14)
    plt.xlabel("Índice Económico (Promedio Trimestral)", fontsize=12)
    plt.ylabel("Monto Estimado del Delito (USD)", fontsize=12)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    plt.savefig(output_img, dpi=300)
    print(f"Visualización guardada en: {output_img}")

if __name__ == "__main__":
    generate_analytics()