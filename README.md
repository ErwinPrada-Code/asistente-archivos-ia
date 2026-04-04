# 🤖 Asistente de Archivos con IA

> Sube un PDF o TXT y hazle preguntas en lenguaje natural desde una interfaz web.

---

## 📋 Descripción

El Asistente de Archivos con IA es una aplicación web que permite al usuario cargar un documento (PDF o TXT) y hacerle preguntas en lenguaje natural. La IA lee el contenido del archivo y responde basándose en él, manteniendo el contexto de toda la conversación.

Por ejemplo, si cargas un contrato puedes preguntar: *"¿Cuánto debo pagar según este contrato?"* y la IA te responderá con la información exacta del documento.

Al finalizar, puedes descargar el historial completo de la conversación en formato `.txt`.

---

## 🛠️ Tecnologías utilizadas

- **Python 3.13** — lenguaje principal del proyecto
- **Groq API + LLaMA 3.1** — modelo de inteligencia artificial que procesa y responde las preguntas
- **Streamlit** — interfaz web interactiva del programa
- **pdfplumber** — librería para extraer texto de archivos PDF
- **python-dotenv** — manejo seguro de variables de entorno (API Key)

---

## ✅ Requisitos previos

Antes de instalar el proyecto necesitas tener lo siguiente:

1. **Python 3.10 o superior** instalado en tu computador. Puedes descargarlo en [python.org](https://www.python.org/).
2. **Una API Key de Groq** — es gratuita y la puedes obtener en [groq.com](https://groq.com). Solo debes crear una cuenta y generar una clave en la sección "API Keys".

---

## ⚙️ Instalación

Sigue estos pasos en orden para configurar el proyecto en tu computador.

**Paso 1 — Clona el repositorio:**
```bash
git clone https://github.com/ErwinPrada-Code/asistente-archivos-ia
cd asistente-archivos-ia
```

**Paso 2 — Instala las dependencias:**
```bash
pip install -r requirements.txt
```

**Paso 3 — Configura tu API Key:**

Crea un archivo llamado `.env` en la carpeta del proyecto y escribe lo siguiente:
```
GROQ_API_KEY=tu_api_key_aqui
```
Reemplaza `tu_api_key_aqui` con la clave que obtuviste en Groq.

---

## ▶️ Uso

Corre el programa con el siguiente comando:
```bash
streamlit run app.py
```

Al ejecutarlo se abrirá automáticamente una página web en tu navegador. Desde ahí podrás:

1. Subir tu documento PDF o TXT
2. Hacerle preguntas en lenguaje natural
3. Ver el historial completo de la conversación
4. Descargar el historial en formato `.txt`

**Ejemplo de conversación:**
```
Usuario: ¿Cuántos días de vacaciones tengo al año?
IA: Según el documento, tienes derecho a 15 días hábiles de vacaciones al año...

Usuario: ¿Con cuánta anticipación debo pedirlas?
IA: Debes solicitarlas con mínimo 30 días de anticipación...
```

---

## 📁 Estructura del proyecto

```
asistente-archivos-ia/
├── .env                 # API Key (no se sube a GitHub)
├── .gitignore           # Archivos ignorados por Git
├── app.py               # Interfaz web con Streamlit (frontend)
├── main.py              # Lógica principal del programa (backend)
├── README.md            # Documentación del proyecto
└── requirements.txt     # Librerías necesarias para correr el proyecto
```

---

## 🏗️ Arquitectura

El proyecto está dividido en dos capas siguiendo el principio de responsabilidad única (SOLID):

- **`main.py` (backend)** — contiene toda la lógica: lectura de archivos, conexión con la IA, manejo del historial y comunicación con Groq.
- **`app.py` (frontend)** — contiene la interfaz web construida con Streamlit: carga de archivos, visualización del chat y descarga del historial.

---

## 👤 Autor

**Erwin Leonardo Prada Verdugo**

- GitHub: [@ErwinPrada-Code](https://github.com/ErwinPrada-Code)
- LinkedIn: [Erwin Prada](https://www.linkedin.com/in/erwin-prada-b06b16364)
