import streamlit as st
import random
import base64

st.set_page_config(page_title="Trivia Personal", page_icon="🎮", layout="centered")

# 🎨 CSS personalizado
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #667eea, #764ba2);
}

.main {
    background: transparent;
}

.card {
    background: white;
    padding: 20px;
    border-radius: 20px;
    margin-bottom: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
}

h1 {
    text-align: center;
    color: white;
}

.result-box {
    background: white;
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🎮 ¿Qué tanto sabes de mí?</h1>", unsafe_allow_html=True)

# 🔊 función sonido
def play_sound(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
        b64 = base64.b64encode(data).decode()
        md = f"""
        <audio autoplay>
        <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
        </audio>
        """
        st.markdown(md, unsafe_allow_html=True)

# Preguntas
preguntas = [
    {
        "pregunta": "¿Cuál es nuestro aniversario?",
        "opciones": ["4 de julio", "15 de marzo", "22 de agosto", "1 de enero"],
        "respuesta": "4 de julio"
    },
    {
        "pregunta": "¿Cuál es mi cumpleaños?",
        "opciones": ["17 de octubre", "12 de mayo", "30 de diciembre", "9 de abril"],
        "respuesta": "17 de octubre"
    },
    {
        "pregunta": "¿En qué año nos conocimos?",
        "opciones": ["2022", "2020", "2021", "2023"],
        "respuesta": "2022"
    },
    {
        "pregunta": "¿Cuál es mi color favorito?",
        "opciones": ["Negro", "marron", "Azul", "Verde"],
        "respuesta": "marron"
    },
    {
        "pregunta": "¿Qué me gusta más?",
        "opciones": ["Viajar", "Dormir", "Comer", "Escuchar música"],
        "respuesta": "Escuchar música"
    }
]

# Estado
if "preguntas_random" not in st.session_state:
    st.session_state.preguntas_random = random.sample(preguntas, len(preguntas))

# Progreso
st.progress(0)

# Formulario
with st.form("trivia_form"):
    respuestas_usuario = []

    for i, p in enumerate(st.session_state.preguntas_random):
        opciones = p["opciones"].copy()
        random.shuffle(opciones)

        st.markdown(f"<div class='card'><b>{i+1}. {p['pregunta']}</b>", unsafe_allow_html=True)

        respuesta = st.radio(
            "",
            opciones,
            key=f"pregunta_{i}"
        )

        st.markdown("</div>", unsafe_allow_html=True)

        respuestas_usuario.append(respuesta)

    submit = st.form_submit_button("🚀 Enviar respuestas")

# Evaluación
if submit:
    play_sound("sounds/click.mp3")

    puntaje = 0

    for i, p in enumerate(st.session_state.preguntas_random):
        if respuestas_usuario[i] == p["respuesta"]:
            puntaje += 1

    progreso = puntaje / 5
    st.progress(progreso)

    st.markdown("<div class='result-box'>", unsafe_allow_html=True)
    st.subheader(f"Resultado: {puntaje}/5")

    if puntaje == 5:
        st.balloons()
        play_sound("sounds/win.mp3")
        st.success("🔥 ¡Perfecto!")
    elif puntaje >= 3:
        st.info("👍 Vas bien")
    else:
        play_sound("sounds/fail.mp3")
        st.warning("💀 Puedes mejorar")

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("🔄 Jugar otra vez"):
        st.session_state.preguntas_random = random.sample(preguntas, len(preguntas))
        for i in range(len(preguntas)):
            st.session_state[f"pregunta_{i}"] = None
        st.rerun()
