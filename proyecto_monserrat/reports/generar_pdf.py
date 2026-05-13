import os
from playwright.sync_api import sync_playwright

def generar_reporte_pdf():
    # El archivo HTML debe estar en la misma carpeta que este script (reports/)
    html_file = "index.html"
    
    # Detectar la ruta al Escritorio de forma dinámica
    # Basado en tu sistema, la ruta es C:\Users\veloz\OneDrive\Desktop
    user_profile = os.path.expanduser("~")
    desktop_path = os.path.join(user_profile, "OneDrive", "Desktop")
    
    # Si por algún motivo cambias de PC o dejas de usar OneDrive, esto lo respalda:
    if not os.path.exists(desktop_path):
        desktop_path = os.path.join(user_profile, "Desktop")
        
    pdf_output_path = os.path.join(desktop_path, "Reporte_Monserrat_Final.pdf")
    
    # Obtener la ruta absoluta del HTML para el navegador
    ruta_absoluta_html = os.path.abspath(html_file).replace('\\', '/')
    file_url = f"file:///{ruta_absoluta_html}"
    
    print("Iniciando motor de renderizado (Chromium)...")
    
    with sync_playwright() as p:
        # Lanzamos el navegador
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print(f"Cargando visualizaciones 3D y Gráficos...")
        
        # Cargamos el archivo y esperamos a que el JavaScript termine de ejecutarse
        page.goto(file_url, wait_until="networkidle")
        
        # Damos un segundo extra para que Three.js y Chart.js terminen de renderizar
        page.wait_for_timeout(2000)
        
        print(f"Capturando PDF en el Escritorio...")
        
        # Generamos el PDF
        page.pdf(
            path=pdf_output_path,
            format="A4",
            print_background=True,
            margin={"top": "0cm", "bottom": "0cm", "left": "0cm", "right": "0cm"}
        )
        
        browser.close()
        print(f"Éxito. El reporte está en tu escritorio: {pdf_output_path}")

if __name__ == "__main__":
    generar_reporte_pdf()