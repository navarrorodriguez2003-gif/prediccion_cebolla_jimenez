import streamlit as st
import os

# --- 1. CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(page_title="Monitor Jiménez Pro", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #0E1117; }
    .titulo-principal { 
        color: white; font-size: 35px; font-weight: bold; text-align: center; 
        background-color: #1B5E20; padding: 15px; border-radius: 12px;
    }
    .caja-info { 
        background-color: #E8F5E9; color: #2E7D32; padding: 25px; border-radius: 15px; 
        border-left: 10px solid #4CAF50; font-size: 20px; margin-bottom: 20px;
    }
    .card-enfermedad { 
        background-color: #1A1C24; padding: 20px; border-radius: 12px; color: white; 
        border-left: 8px solid #FF9800; margin-bottom: 20px;
    }
    /* Estilo para los botones de voz */
    .stButton > button { 
        border-radius: 10px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. FUNCIÓN DE VOZ (MÉTODO DE BOTÓN DIRECTO) ---
def hablar(texto):
    """Genera el audio y lo reproduce automáticamente al pulsar el botón"""
    # Limpiamos el texto de caracteres especiales para la URL
    t = texto.replace(" ", "%20").replace("\n", "%20").replace(".", "%20")
    audio_url = f"https://translate.google.com/translate_tts?ie=UTF-8&q={t}&tl=es&client=tw-ob"
    # El componente de audio con autoplay suele funcionar tras un click en un botón de Streamlit
    st.markdown(f'<audio src="{audio_url}" autoplay></audio>', unsafe_allow_html=True)

def buscar_foto(nombre):
    for ext in ['.jpg', '.png', '.jpeg', '.JPG']:
        ruta = f"{nombre}{ext}"
        if os.path.exists(ruta): return ruta
    return None

# --- 3. NAVEGACIÓN ---
if 'seccion' not in st.session_state: st.session_state.seccion = "inicio"

st.markdown('<h1 class="titulo-principal">🧅 ASISTENTE AGRÍCOLA - JIMÉNEZ</h1>', unsafe_allow_html=True)

col_nav = st.columns(3)
if col_nav[0].button("🔮 PREDICCIÓN"): st.session_state.seccion = "prediccion"
if col_nav[1].button("🦠 SALUD"): st.session_state.seccion = "salud"
if col_nav[2].button("🚜 COSECHA"): st.session_state.seccion = "cosecha"

st.divider()

# --- 4. SECCIONES ---

if st.session_state.seccion == "prediccion":
    st.header("🔮 Información y Predicción")
    info_p = (
        "CALENDARIO: Siembra en octubre y noviembre. Cosecha factible en abril y mayo. "
        "PREDICCIÓN: Probabilidad de lluvia del 15 por ciento. Ciclo seco. "
        "CONSEJO: Monitorear el riego para evitar rajado por calor extremo."
    )
    st.markdown(f'<div class="caja-info">{info_p}</div>', unsafe_allow_html=True)
    if st.button("🔊 ESCUCHAR INFORMACIÓN"):
        hablar(info_p)

elif st.session_state.seccion == "salud":
    st.header("🦠 Salud Vegetal")
    enf_datos = [
        {"n": "Mildiu", "f": "mildiu", "s": "Moho gris en hojas.", "c": "Mancozeb o Metalaxil."},
        {"n": "Tizón de la hoja", "f": "tizon de la hoja", "s": "Manchas con halo.", "c": "Ciprodinil."},
        {"n": "Pudrición blanca", "f": "pudricion blanca", "s": "Moho blanco en base.", "c": "Tolclofos-metil."},
        {"n": "Mancha púrpura", "f": "mancha purpura", "s": "Lesiones moradas.", "c": "Clorotalonil."},
        {"n": "Fusariosis", "f": "fusariosis", "s": "Raíces podridas.", "c": "Solarización."},
        {"n": "Podredumbre basal", "f": "podredumbre basal", "s": "Base aguada.", "c": "Drenaje."},
        {"n": "Moho negro", "f": "moho negro", "s": "Polvo negro.", "c": "Curado seco."}
    ]

    for e in enf_datos:
        with st.container():
            c1, c2 = st.columns([1, 2])
            with c1:
                foto = buscar_foto(e['f'])
                if foto: st.image(foto, use_container_width=True)
                else: st.warning(f"Foto: {e['f']}")
            with c2:
                st.markdown(f'<div class="card-enfermedad"><h3>{e["n"]}</h3><p>{e["s"]} Control: {e["c"]}</p></div>', unsafe_allow_html=True)
                if st.button(f"🔊 Oír {e['n']}", key=f"btn_{e['f']}"):
                    hablar(f"Enfermedad {e['n']}. Síntomas {e['s']}. Control {e['c']}")
            st.write("---")

elif st.session_state.seccion == "cosecha":
    st.header("🚜 Guía de Cosecha")
    info_c = (
        "INICIO: Cosechar cuando el 70 por ciento de los cuellos doblen. "
        "MESES: Abril y Mayo son los mejores meses para Jiménez. "
        "CURADO: 3 días al sol para cerrar escamas. "
        "CORTE: A 2 centímetros del bulbo. "
        "ALMACÉN: Humedad del 65 por ciento y temperatura de 0 a 5 grados."
    )
    st.markdown(f'<div class="caja-info" style="background-color:#E3F2FD; color:#0D47A1; border-left-color:#2196F3;">{info_c}</div>', unsafe_allow_html=True)
    if st.button("🔊 ESCUCHAR COSECHA"):
        hablar(info_c)