import pdfplumber
import groq
from dotenv import load_dotenv
import tkinter as tk
from tkinter import filedialog
import os

# Carga la api key
def cargar_api_key():
     load_dotenv()
     return os.getenv("GROQ_API_KEY")

# Usuario escoge documento
def buscar_documento():
     # Iniciar tkinter
    root = tk.Tk()
    root.withdraw()
    return filedialog.askopenfilename()

# Verifica que el usuario halla escogido un documento
def verificar_hay_documento(documento):
     while not documento:
          documento = buscar_documento()
     return documento
     
# Verifica si el documento es .pdf o .txt
def verificar_tipo_de_documento(nombre_documento):
    informacion_documento = ""
    if nombre_documento.endswith(".pdf"):
        with pdfplumber.open(nombre_documento) as pdf:
            for pagina in pdf.pages[:3]:
                informacion_documento += pagina.extract_text()
    else:
        with open(nombre_documento, "r", encoding="utf-8") as archivo:
                informacion_documento = archivo.read()
    return informacion_documento

# Retorna información del documento en string
def informacion_documento_en_string():
     documento = buscar_documento()
     documento = verificar_hay_documento(documento)
     return verificar_tipo_de_documento(documento)

# Conectar con groq
def conectar_groq(api_key):
    return groq.Groq(api_key=api_key)          

# Agregar informacion en el historial user
def agregar_informacion_historial_usuario(pregunta):
    return {"role": "user", "content": pregunta}

# Agregar información en el historial assistant
def agregar_informacion_historial_assistant(respuesta):
    return {"role": "assistant", "content": respuesta}

# Preguntar a usuario
def pregunta_usuario():
     return input("Escribe tu pregunta (o 'salir' para terminar):\n")

# Vericar si el usuario quiere salir

# Llamar a Groq
def llamar_groq(historial):
    api_key = cargar_api_key()
    cliente = conectar_groq(api_key)
    respuesta = cliente.chat.completions.create(
        model="llama-3.1-8b-instant",
        max_tokens=1024,
        messages=historial[:1] + historial[-6:]
    )
    return respuesta.choices[0].message.content

def main_principal():
    historial = []
    informacion_documento = informacion_documento_en_string()
    historial.append(agregar_informacion_historial_usuario(informacion_documento))
    while True:
        pregunta = pregunta_usuario()
        if pregunta.lower() == "salir":
            break

        # Agregar pregunta al historial
        historial.append(agregar_informacion_historial_usuario(pregunta))

        # Respuesta de groq
        texto_respuesta = llamar_groq(historial)

        # Agregar respuesta al historial
        historial.append(agregar_informacion_historial_assistant(texto_respuesta))

        print(texto_respuesta)
    
    return "\n\nPrograma terminado"


if __name__ == "__main__":
    main_principal()

