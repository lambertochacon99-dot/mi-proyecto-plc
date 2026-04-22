import streamlit as st

st.title("🤖 AI PLC Copilot")
st.subheader("Generador de Código para Automatización")
st.warning("AVISO: Herramienta de asistencia. El código generado es una sugerencia. Es responsabilidad exclusiva del ingeniero revisar, simular y verificar la seguridad antes de cargar cualquier lógica en un PLC real.")
# Panel lateral: Configuración
plc_brand = st.sidebar.selectbox("Selecciona tu PLC:", ["Siemens S7-1500", "Allen-Bradley", "Schneider"])
io_mapping = st.sidebar.text_area("Mapeo de I/O (Variables):", "Boton_Inicio: I0.0\nMotor: Q0.0")

# Panel central: Prompt
prompt = st.text_area("Describe la función del PLC:", "Ej: Si el Boton_Inicio se activa, enciende el Motor...")

if st.button("Generar Código (IEC 61131-3)"):
    # Aquí iría la conexión a la IA (OpenAI API)
    # Por ahora, simulamos la respuesta para que veas la interfaz
    st.success("Código generado con éxito:")
    st.code(f"""
    // PLC: {plc_brand}
    // Lógica para: {prompt}
    
    IF "Boton_Inicio" THEN
        "Motor" := TRUE;
    END_IF;
    
    // El sistema está listo para conectarse a la API de OpenAI
    """, language='pascal')
