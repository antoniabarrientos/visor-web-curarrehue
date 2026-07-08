import streamlit as st
import streamlit.components.v1 as components

# 1. Configurar la página a pantalla completa
st.set_page_config(
    page_title="Visor APR Trancura", 
    page_icon="🌊", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Inyectar CSS para eliminar el padding (márgenes) por defecto de Streamlit
# Esto es clave para que tu mapa de Leaflet toque los bordes de la pantalla
st.markdown("""
    <style>
        .block-container {
            padding-top: 0rem !important;
            padding-bottom: 0rem !important;
            padding-left: 0rem !important;
            padding-right: 0rem !important;
            max-width: 100% !important;
        }
        /* Ocultar header y footer de Streamlit para un look más limpio */
        header {visibility: hidden;}
        footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# 3. Leer tu archivo HTML
with open("visorweb_final.html", "r", encoding="utf-8") as f:
    html_data = f.read()

# 4. Renderizar el HTML
# Ajusta el height (ej. 850 o 900) dependiendo de qué tan alta quieras la vista
components.html(html_data, height=900, scrolling=False)