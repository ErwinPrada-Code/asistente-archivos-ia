import streamlit as st
import pdfplumber
import main

st.title("🤖 Asistente de archivos con IA")

# El usuario busca y seleciona el documento
def archivo_selecionado():
    return st.file_uploader("Sube tu documento", type=["pdf", "txt"])

# Se mira si el archivo es .pdf o .txt
def tipo_archivo(archivo):
    informacion_documento = ""
    name_archivo = archivo.name
    if name_archivo.endswith(".pdf"):
        with pdfplumber.open(archivo) as pdf:
            for pagina in pdf.pages[:3]:
                informacion_documento += pagina.extract_text()
    else:
        informacion_documento = archivo.read().decode("utf-8")

    return informacion_documento

# Pregunta del usuario
def pregunta():
    return st.chat_input("Escribe tu pregunta...")

# Guardar informacion de pregunta

def guardar_informacion_pregunta(pregunta):
    return main.agregar_informacion_historial_usuario(pregunta)

# Guardar informacion de respuesta de IA 
def guardar_informacion_respuesta(respuesta):
    return main.agregar_informacion_historial_assistant(respuesta)

# Imprimir informacion del historial
def imprimir_historial(historial):
    for clave in historial:
        with st.chat_message(clave["role"]):
            st.write(clave["content"])

# Guardar el historial en formato .txt
def guardar_historial_txt(historial, name):
    string_historial = "FUENTES:\n -> " + name + "\n\n--Historial de la conversación--\n***********************************************\n"
    for clave in historial[1:]:
        if clave["role"] == "user":
            string_historial += "👤 Usuario: " + clave["content"] + "\n\n"
        else:
            string_historial += "🤖 IA: " + clave["content"] + "\n\n"
    return string_historial

# Boton de descargar historial
def descargar_historial(historial):
    st.download_button(
    label="Descargar historial",
    data=historial,
    file_name="historial.txt",
    mime="text/plain")
    
# Archivo selecionado
archivo = archivo_selecionado()

# Verificar contenido del archivo
if archivo:
    name_archivo= archivo.name
    informacion_documento = tipo_archivo(archivo)

    # Guardar el la informacion del archivo en historial
    if "historial" not in st.session_state:
            st.session_state.historial = []
            st.session_state.historial.append(main.agregar_informacion_historial_usuario(informacion_documento))
            st.success("¡Archivo cargado correctamente!")
        
    if "hay_preguntas" not in st.session_state:
        st.session_state.hay_preguntas = False

    # Almacenar pregunta de usuario
    texto_pregunta = pregunta()

    # Almacenar pregunta y respuesta de IA en historial
    if texto_pregunta:
        st.session_state.historial.append(guardar_informacion_pregunta(texto_pregunta))
        texto_respuesta = main.llamar_groq(st.session_state.historial)
        st.session_state.historial.append(guardar_informacion_respuesta(texto_respuesta))
        st.session_state.hay_preguntas = True

    # Imprimir historial 
    imprimir_historial(st.session_state.historial[1:])

    if st.session_state.hay_preguntas:
        # Guardar historial en txt
        txt_historial = guardar_historial_txt(st.session_state.historial, name_archivo)

        # Descargar historial
        descargar_historial(txt_historial)
        










