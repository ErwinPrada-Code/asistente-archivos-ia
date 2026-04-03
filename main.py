import pdfplumber
import groq
from dotenv import load_dotenv
import tkinter as tk
from tkinter import filedialog
import os

# Iniciar tkinter
root = tk.Tk()
root.withdraw()

# Carga las variables del archivo .env
load_dotenv()

# Lee la API Key del archivo .env
api_key = os.getenv("GROQ_API_KEY")

# Leer el documento
informacion_documento = ""
nombre_documento = filedialog.askopenfilename()

# Verificar documento
while not nombre_documento:
    nombre_documento = filedialog.askopenfilename()

if nombre_documento.endswith(".pdf"):
    with pdfplumber.open(nombre_documento) as pdf:
        for pagina in pdf.pages[:3]:
            informacion_documento += pagina.extract_text()
else:
    with open(nombre_documento, "r", encoding="utf-8") as archivo:
            informacion_documento = archivo.read()

# Conectar con Gemini
cliente = groq.Groq(api_key=api_key)          

historial = [
    {
        "role": "user",
        "content": "Aquí está el documento:\n\n" + informacion_documento
    }
]

while True:
    pregunta = input("Escribe tu pregunta (o 'salir' para terminar):\n")
    if pregunta.lower() == "salir":
        break

    # Agregar pregunta al historial
    historial.append({
        "role": "user",
        "content": pregunta
    })

    # Llamar a Groq con todo el historial
    respuesta = cliente.chat.completions.create(
        model="llama-3.1-8b-instant",
        max_tokens=1024,
        messages=historial
    )

    # Extraer texto de la respuesta
    texto_respuesta = respuesta.choices[0].message.content

    # Agregar respuesta al historial
    historial.append({
        "role": "assistant",
        "content": texto_respuesta
    })

    print(texto_respuesta)

print("\n\nPrograma terminado")