import streamlit as st
from supabase import create_client
import requests

BACKEND_URL = st.secrets["BACKEND_URL"] 
supase_url = st.secrets["SUPABASE_URL"]
supabase_key = st.secrets["SUPABASE_KEY"]
supabase = create_client(supase_url, supabase_key)

st.sidebar.text(st.session_state.user.email if st.session_state.user else "No user")
if st.sidebar.button("Cerrar sesión"):
    supabase.auth.sign_out()
    st.session_state.user = None
    st.session_state.access_token = None
    st.session_state.colorized_url = None
    st.session_state.video_url = None
    st.session_state.original_url = None
    st.session_state.uploaded_file_data = None

    st.rerun()

st.title("Reviviendo Imágenes4")

# -- Estado de sesion
if "user" not in st.session_state:
    st.session_state.user = None
if "access_token" not in st.session_state:
    st.session_state.access_token = None
if "colorized_url" not in st.session_state:
    st.session_state.colorized_url = None
if "video_url" not in st.session_state:
    st.session_state.video_url = None
if "original_url" not in st.session_state:
    st.session_state.original_url = None
if "uploaded_file_data" not in st.session_state:
    st.session_state.uploaded_file_data = None

if st.session_state.user is None:
    st.title("Reviviendo Imagenes - Iniciar sesión")
    tab_login, tab_register = st.tabs(["Iniciar sesión", "Registrarse"])

    with tab_login:
        email = st.text_input("Correo electrónico", key="login_email")
        password = st.text_input("Contraseña", type="password", key="login_password")
        if st.button("Entrar"):
            try:
                response = supabase.auth.sign_in_with_password({"email": email, "password": password})
                st.session_state.user = response.user
                st.session_state.access_token = response.session.access_token
                st.success("Inicio de sesión exitoso")
                st.rerun()
            except Exception as e:
                st.error(f"Error al iniciar sesión: {e}")

    with tab_register:
        email = st.text_input("Correo electrónico", key="register_email")
        password = st.text_input("Contraseña", type="password", key="register_password")
        if st.button("Registrarse"):
            try:
                response = supabase.auth.sign_up({"email": email, "password": password})
                st.success("Registro exitoso. Por favor, verifica tu correo electrónico.")
            except Exception as e:
                st.error(f"Error al registrarse: {e}")

    st.stop()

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
        st.success("Video generado exitosamente")
        st.video(st.session_state.video_url, alt="Video generado a partir del prompt")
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
        response = requests.post(
            f"{BACKEND_URL}/generate-video",
            json={"prompt": prompt},
            headers={"Authorization": f"Bearer {st.session_state.access_token}"},
        )
        if response.ok:
            st.session_state.video_url = response.json()["video_url"]
            st.rerun()
        else:
            st.error(f"Error {response.status_code}: {response.text}")
with col3:
    st.header("An owl")
    st.image("https://static.streamlit.io/examples/owl.jpg")
