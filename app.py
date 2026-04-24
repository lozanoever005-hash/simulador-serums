import streamlit as st

# Configuración de página
st.set_page_config(page_title="Simulador SERUMS Farmacia", layout="centered")

# --- SEGURIDAD DE ACCESO ---
def comprobar_acceso():
    if "autenticado" not in st.session_state:
        st.session_state["autenticado"] = False

    if not st.session_state["autenticado"]:
        st.title("🔐 Acceso Restringido")
        email = st.text_input("Correo electrónico registrado")
        password = st.text_input("Contraseña", type="password")
        
        if st.button("Ingresar"):
            # Aquí puedes cambiar el correo y la contraseña a tu gusto
            if email == "usuario@correo.com" and password == "serums2026":
                st.session_state["autenticado"] = True
                st.rerun()
            else:
                st.error("Credenciales incorrectas")
        return False
    return True

if comprobar_acceso():
    st.title("📚 Simulador SERUMS 2026-1 (Farmacia)")
    st.write("Practica con las preguntas oficiales. Al marcar una opción verás el fundamento.")

    # --- BANCO DE PREGUNTAS ---
    # He extraído estas directamente de tu documento PDF
    banco_preguntas = [
        {
            "id": 1,
            "pregunta": "En el CS 1-4 con comunidad afroperuana, se busca fortalecer la aplicación del enfoque intercultural con la participación de autoridades y personal de salud... ¿Cómo se describe esta acción?",
            "opciones": ["Diálogo en salud", "Pertinencia cultural", "Adecuación Intercultural", "Participación ciudadana"],
            "correcta": "Adecuación Intercultural",
            "fundamento": "La Adecuación Intercultural implica adaptar los servicios de salud a las necesidades y cultura de la población.",
            "fuente": "PDF Farmacia pág. 1"
        },
        {
            "id": 2,
            "pregunta": "¿En qué situación se encuentra la salud de los pacientes con traumatismo encéfalo craneano y fracturas expuestas tras un terremoto?",
            "opciones": ["Vulnerabilidad", "Emergencia", "Urgencia", "Damnificado"],
            "correcta": "Emergencia",
            "fundamento": "Una Emergencia es toda condición que requiere atención inmediata porque pone en peligro la vida.",
            "fuente": "PDF Farmacia pág. 1"
        },
        {
            "id": 3,
            "pregunta": "Secuencia que comprende las fases de transporte del producto farmacéutico termo-sensible manteniendo la temperatura aprobada:",
            "opciones": ["La conservación de temperatura", "El control de temperatura", "La cadena de frío", "El mapeo térmico"],
            "correcta": "La cadena de frío",
            "fundamento": "La cadena de frío garantiza la integridad de productos termo-sensibles mediante logística térmica.",
            "fuente": "PDF Farmacia pág. 1"
        },
        {
            "id": 67,
            "pregunta": "¿Cuál es la temperatura de conservación de las vacunas?",
            "opciones": ["+2°C a +8°C", "-2°C a -8°C", "-2°C a -10°C", "+2°C a +10°C"],
            "correcta": "+2°C a +8°C",
            "fundamento": "La normativa estándar para la mayoría de vacunas exige un rango de temperatura refrigerada entre 2 y 8 grados Celsius.",
            "fuente": "PDF Farmacia pág. 7"
        }
    ]

    # --- LÓGICA DEL EXAMEN ---
    for p in banco_preguntas:
        with st.container():
            st.markdown(f"### Pregunta {p['id']}")
            st.write(p['pregunta'])
            
            respuesta = st.radio("Selecciona una alternativa:", p['opciones'], key=f"pregunta_{p['id']}", index=None)
            
            if respuesta:
                if respuesta == p['correcta']:
                    st.success("✅ ¡Correcta!")
                else:
                    st.error(f"❌ Incorrecta. La respuesta es: {p['correcta']}")
                
                with st.expander("Ver Fundamentación"):
                    st.write(p['fundamento'])
                    st.caption(f"Fuente: {p['fuente']}")
            st.divider()

    if st.button("Cerrar Sesión"):
        st.session_state["autenticado"] = False
        st.rerun()