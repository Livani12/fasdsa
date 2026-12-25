import base64
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Un nuevo universo te espera · 2027", page_icon="🎆", layout="wide")

ROOT = Path(__file__).parent
BASE = ROOT if (ROOT / "index.html").exists() else ROOT / "anio_nuevo_2027"
admin = "admin" in st.query_params

def read(name):
    return (BASE / name).read_text(encoding="utf-8")

html = read("admin/index.html" if admin else "index.html")
src = "../config.js" if admin else "config.js"
html = html.replace(f'<script src="{src}"></script>', f"<script>{read('config.js')}</script>")

# Dentro de Streamlit no hay rutas relativas: las imágenes y el video van incrustados
for name, mime in [("earth.jpg", "image/jpeg"), ("moon.jpg", "image/jpeg"),
                   ("livani.jpg", "image/jpeg"), ("livani.mp4", "video/mp4")]:
    if f"assets/{name}" in html:
        data = base64.b64encode((BASE / "assets" / name).read_bytes()).decode()
        html = html.replace(f"assets/{name}", f"data:{mime};base64,{data}")

# Para que "Compartir" envíe la dirección real de la app
html = html.replace("+location.href;", "+parent.location.href.replace('/~/+','');")

st.markdown("""<style>
header, footer, [data-testid="stToolbar"] {display:none !important}
iframe {position:fixed; inset:0; width:100vw !important; height:100dvh !important; border:0; z-index:999}
</style>""", unsafe_allow_html=True)
st.iframe(html, height=800)
