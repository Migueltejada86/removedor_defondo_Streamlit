# 🧠 AI Background Remover PRO

Una potente y minimalista aplicación web creada con Streamlit y Python que utiliza inteligencia artificial para eliminar instantáneamente el fondo de cualquier imagen.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://removedor-de-fondo-app.streamlit.app/)

> **Accede a la aplicación en vivo aquí:**
>👉 [removedor-de-fondo-app.streamlit.app](https://removedor-de-fondo-app.streamlit.app/)

### 📸 Demostración

*(Aquí vas a agregar 3-4 imágenes o un GIF)*

**Ejemplo de uso:**

![Antes y Después - Ejemplo 1](assets/Animation.gif)


## ✨ Características
- **Procesamiento por Lotes:** Sube múltiples imágenes a la vez.
- **Comparación Interactiva:** Slider antes/después para verificar la precisión de la IA.
- **Modo Oscuro Custom:** Interfaz optimizada para una experiencia visual profesional.
- **Historial de Sesión:** Mantén registro de las imágenes procesadas durante la sesión.
- **Privacidad:** Procesamiento rápido y descarga directa en formato PNG transparente.

## 🛠️ Tecnologías utilizadas
- [Streamlit](https://streamlit.io/) - Framework para la interfaz web.
- [Rembg](https://github.com/danielgatis/rembg) - Librería basada en ONNX para remover fondos.
- [Pillow](https://python-pillow.org/) - Procesamiento de imágenes.
- [Streamlit Image Comparison](https://github.com/fcakyon/streamlit-image-comparison) - Componente visual interactivo.

### 🚀 Cómo funciona

1. El usuario sube una o varias imágenes.
2. La librería **rembg** (modelo de segmentación basado en IA) detecta automáticamente el sujeto principal.
3. Se genera una máscara y se elimina el fondo, dejando solo el sujeto con transparencia.
4. Se muestra el resultado con un slider interactivo para comparar.
5. El usuario puede descargar la imagen procesada en formato **PNG transparente**.

Todo el procesamiento es rápido y se ejecuta en el servidor de Streamlit.

## 🚀 Instalación Local
1. Clona el repositorio:
   ```bash
   git clone [https://github.com/Migueltejada86/removedor_defondo_Streamlit.git](https://github.com/Migueltejada86/removedor_defondo_Streamlit.git)
   ```
2. Instala las dependencias:
    ```bash
   pip install -r requirements.txt
    ```
3. Ejecuta la aplicación:
    ```bash
   streamlit run main.py
    ```
## ✍️ Autor
GitHub: @Migueltejada86 🐍x💻




