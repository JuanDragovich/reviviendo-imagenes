import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.sidebar.text("Usuario")
st.sidebar.button("Cerrar sesión")

st.title("Reviviendo Imágenes4")

# -- Estado de sesion
if "colorized_url" not in st.session_state:
    st.session_state.colorized_url = None
if "video_url" not in st.session_state:
    st.session_state.video_url = None
if "original_url" not in st.session_state:
    st.session_state.original_url = None
if "uploaded_file_data" not in st.session_state:
    st.session_state.uploaded_file_data = None

step1_done = st.session_state.colorized_url is not None
step2_done = st.session_state.video_url is not None

tab_orig, tab_color, tab_vid = st.tabs(["Orginal", "Color", "Video"])
with tab_orig:
    st.header("Imagen Original")
    if st.session_state.uploaded_file_data:
        st.image(st.session_state.uploaded_file_data, caption="Imagen Original", use_column_width=True)
    else:
        st.markdown("Sube una imagen")

with tab_color:
    st.header("Imagen Colorizada")  
    if step1_done:
        st.image(f"{BACKEND_URL}{st.session_state.colorized_url}", caption="Imagen Colorizada", use_column_width=True)
    else:
        st.markdown("Esperando imagen colorizada")
with tab_vid:
    st.header("Video Colorizado")
    if step2_done:
        video = st.session_state.video_url
        st.video(video if video.startswith("http") else f"{BACKEND_URL}{video}")
    else:   
        st.markdown("Esperando video")

st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    st.header("A cat")
    st.image(
      "https://static.streamlit.io/examples/cat.jpg")

with col2:
    prompt = st.text_input("Prompt", placeholder="Describe el video que quieres generar")
    if st.button("Generar video",disabled =not prompt):
        response = requests.post(f"{BACKEND_URL}/generate-video", json={"prompt": prompt})
        if response.status_code == 200:
            st.session_state.video_url = response.json()["video_url"]
            st.success("Video generado exitosamente")
        else:
#           st.error(f"Error {response.status_code}: {response.text}")
# Sin crédito en Replicate (402): simulamos que generó bien
#        st.session_state.video_url = "https://replicate.delivery/xezq/bzpzTKcx3k4JE1fUY4rT0cHlNf928ytwKFbomMEFCAiisloXA/tmpcgfvti4w.mp4"
            st.success(f"Video generado exitosamente (simulado) Error {response.status_code}")
with col3:
    st.header("An owl")
    st.image("https://static.streamlit.io/examples/owl.jpg")
