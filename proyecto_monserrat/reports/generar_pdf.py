import os
from playwright.sync_api import sync_playwright

def generar_reporte_pdf():
    html_file = "index.html"
    
    # Detección de la ruta del Escritorio
    user_profile = os.path.expanduser("~")
    desktop_path = os.path.join(user_profile, "OneDrive", "Desktop")
    
    if not os.path.exists(desktop_path):
        desktop_path = os.path.join(user_profile, "Desktop")
        
    pdf_output_path = os.path.join(desktop_path, "Reporte_Monserrat_Final.pdf")
    
    ruta_absoluta_html = os.path.abspath(html_file).replace('\\', '/')
    file_url = f"file:///{ruta_absoluta_html}"
    
    print("Iniciando motor de renderizado (Chromium)...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print("Cargando HTML y aplicando estilos estáticos a color para PDF...")
        
        page.goto(file_url, wait_until="networkidle")
        
        # INYECCIÓN DE CSS PARA PDF
        # Esto anula el GSAP, hace los textos legibles y colorea el mapa estáticamente
        css_impresion = """
        /* Ocultar barra de progreso de lectura */
        #reading-progress { display: none !important; }
        
        /* Forzar visibilidad y formato del Scrollytelling */
        .scrolly-step { 
            opacity: 1 !important; 
            transform: none !important;
            margin-bottom: 2rem !important; /* Elimina el margen gigante de scroll */
            min-height: auto !important;
            box-shadow: none !important;
            border-color: #e5e5e5 !important;
        }
        
        /* Pintar el Mapa de Chile estáticamente con la paleta de colores */
        #reg-RM { fill: #d4af37 !important; } /* RM en Oro (Crítico) */
        #reg-NORTE, #reg-CENTRO_N, #reg-CENTRO_S, #reg-SUR, #reg-AUSTRAL { 
            fill: #050505 !important; /* Resto en Negro */
        }
        
        /* Ajustar la estructura de las columnas para que quepan en papel A4 */
        .scrolly-container {
            display: flex !important;
            align-items: flex-start !important;
            margin: 2rem 0 !important;
        }
        .scrolly-map-column {
            position: static !important;
            height: 600px !important;
        }
        """
        page.add_style_tag(content=css_impresion)
        
        # Esperamos 3 segundos para que Three.js y Chart.js rendericen completamente
        page.wait_for_timeout(3000)
        
        print("Capturando PDF a todo color en el Escritorio...")
        
        page.pdf(
            path=pdf_output_path,
            format="A4",
            print_background=True,
            margin={"top": "0cm", "bottom": "0cm", "left": "0cm", "right": "0cm"}
        )
        
        browser.close()
        print(f"Exito. El reporte estatico y a color esta en tu escritorio: {pdf_output_path}")

if __name__ == "__main__":
    generar_reporte_pdf()