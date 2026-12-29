# app.py
import streamlit as st

from enrutador import clasificar_intencion
from agentes import ejecutar_agente_investigador, ejecutar_agente_analista

st.set_page_config(page_title="Enjambre IA | Consultoría", page_icon="🧠", layout="centered")

st.title("🧠 Enjambre de Consultoría IA")
st.markdown("Introduce tu consulta. Nuestro **Router AI** decidirá qué especialista debe resolverla.")
st.divider()

with st.form(key="formulario_consulta"):
    consulta_usuario = st.text_area(
        "Consulta técnica o matemática",
        placeholder="Ej: ¿Qué es el modelo Transformer? o ¿Cuánto es la raíz cuadrada de 144 por 5?",
    )
    boton_enviar = st.form_submit_button("Enviar consulta al enjambre")

AGENTES = {
    "calculo": ("Analista de Datos", ejecutar_agente_analista),
    "investigacion": ("Investigador Senior", ejecutar_agente_investigador),
}

if boton_enviar:
    consulta = consulta_usuario.strip()

    if not consulta:
        st.warning("⚠️ Por favor, introduce una consulta antes de enviar.")
        st.stop()

    try:
        with st.spinner("El Director de Operaciones está analizando la solicitud..."):
            intencion = clasificar_intencion(consulta)

        if intencion == "saludo":
            st.info("👋 ¡Hola! Hazme una pregunta técnica o plantéame un cálculo.")
            st.stop()

        st.info(f"🔀 El Router ha clasificado la consulta como: **{intencion.upper()}**")
        nombre_agente, ejecutar = AGENTES[intencion]

        with st.spinner(f"{nombre_agente} está trabajando en la respuesta..."):
            respuesta_final = ejecutar(consulta)

        st.success(f"✅ Tarea completada por: **{nombre_agente}**")
        with st.container(border=True):
            st.markdown("### Respuesta del agente")
            st.markdown(respuesta_final)

    except Exception as e:
        st.error(f"❌ Ha ocurrido un error: {e}")