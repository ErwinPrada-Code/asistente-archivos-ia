import streamlit as st
import pdfplumber
import main

st.title("Asistente de archivos con IA")

archivo = st.file_uploader("Sube tu documento", type=["pdf", "txt"])

if archivo:
    informacion_documento = ""
    name_archivo = archivo.name
    if name_archivo.endswith(".pdf"):
        with pdfplumber.open(archivo) as pdf:
            for pagina in pdf.pages[:3]:
                informacion_documento += pagina.extract_text()
    else:
        informacion_documento = archivo.read().decode("utf-8")

    if "historial" not in st.session_state:
        st.session_state.historial = []
        st.session_state.historial.append(main.agregar_informacion_historial_usuario(informacion_documento))
        
    st.success("¡Archivo cargado correctamente!")

    pregunta = st.chat_input("Escribe tu pregunta...")

    if pregunta:
        st.session_state.historial.append(main.agregar_informacion_historial_usuario(pregunta))
        texto_respuesta = main.llamar_groq(st.session_state.historial)
        st.session_state.historial.append(main.agregar_informacion_historial_assistant(texto_respuesta))
    
    for clave in st.session_state.historial[1:]:
         with st.chat_message(clave["role"]):
            st.write(clave["content"])
