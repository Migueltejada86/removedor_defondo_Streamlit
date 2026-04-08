import streamlit as st
from PIL import Image
from rembg import remove
from io import BytesIO
from streamlit_image_comparison import image_comparison

st.set_page_config(page_title="AI Background Remover PRO", layout="wide")

# ---------- CSS CORREGIDO (SIN LETRAS EN EL FRONT) ----------
st.markdown("""
    <style>
    /* 1. FONDO GLOBAL */
    .stApp {
        background-color: #0e1117;
        color: #FFFFFF;
    }

    /* 2. UPLOADER */
    [data-testid="stFileUploader"] {
        background-color: #161b22;
        border: 1px dashed #30363d;
        border-radius: 10px;
        padding: 15px;
    }

    [data-testid="stFileUploader"] button {
        background-color: #21262d !important;
        color: white !important;
        border: 1px solid #4f535b !important;
    }

    [data-testid="stFileUploaderIcon"] {
        color: #ff4b4b !important;
    }

    [data-testid="stFileUploader"] label, 
    [data-testid="stFileUploader"] small {
        color: #8b949e !important;
    }

    /* 3. BOTONES DE ACCIONES RÁPIDAS */
    div.stButton > button {
        background-color: #21262d;
        color: white !important;
        border: 1px solid #30363d;
        border-radius: 8px;
        width: 100%; 
    }

    /* ESTE ES EL EFECTO DE BRILLO PARA EL BOTÓN CON LA MARCA ✨ */
    /* Nota: Usamos una técnica de atributo para detectar el emoji */
    div.stButton > button:hover {
        border-color: #ff4b4b;
        color: #ff4b4b !important;
        background-color: #1c1e23;
    }

    /* 4. SEPARADORES */
    hr { border-top: 1px solid #30363d; }
    </style>
    """, unsafe_allow_html=True)
# ---------- SESSION ----------
if "history" not in st.session_state:
    st.session_state.history = []
if "last_result" not in st.session_state:
    st.session_state.last_result = None


def process_image(uploaded_file):
    image = Image.open(uploaded_file)
    image.thumbnail((800, 800))
    output = remove(image)
    buffer = BytesIO()
    output.save(buffer, format="PNG")
    return image, output, buffer.getvalue()


# ---------- UI ----------
st.title("🧠 AI Background Remover PRO")

# Uploader
uploaded_files = st.file_uploader(
    "Arrastrá tus imágenes aquí",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)
# ---------- ORGANIZACIÓN DE BOTONES ----------
if uploaded_files:
    st.write("### 🚀 Acciones rápidas")
    cols_botones = st.columns(3)

    # Determinamos cuál es el último archivo subido
    ultimo_archivo = uploaded_files[-1].name

    for i, file in enumerate(uploaded_files):
        # Si es el último, le ponemos una marca de texto
        marca = " ✨" if file.name == ultimo_archivo else ""
        nombre_boton = f"Procesar: {file.name[:12]}...{marca}"

        with cols_botones[i % 3]:
            # Usamos una clave única y un estilo que podemos capturar
            if st.button(nombre_boton, key=f"btn_{file.name}_{i}"):
                with st.spinner(f"Limpiando {file.name}..."):
                    original, output, img_bytes = process_image(file)
                    st.session_state.last_result = {
                        "name": file.name,
                        "original": original,
                        "output": output,
                        "bytes": img_bytes
                    }
                    st.session_state.history.append({"name": file.name, "image": img_bytes})
                st.rerun()

# ---------- RESULTADO ACTUAL ----------
if st.session_state.last_result:
    st.divider()
    res = st.session_state.last_result
    st.subheader(f"🔥 Resultado: {res['name']}")

    image_comparison(img1=res["original"], img2=res["output"], label1="Original", label2="Sin Fondo")

    st.download_button("⬇️ Descargar PNG", data=res["bytes"], file_name=f"no_bg_{res['name']}", mime="image/png")

# ---------- HISTORIAL ----------
st.divider()
st.subheader("📁 Historial")
if st.session_state.history:
    h_cols = st.columns(5)
    for i, item in enumerate(reversed(st.session_state.history)):
        with h_cols[i % 5]:
            st.image(item["image"], caption=item["name"], use_container_width=True)