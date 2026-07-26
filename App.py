import streamlit as st
import os
import PyPDF2
from groq import Groq
 
st.set_page_config(page_title="Agent-AI", layout="centered")
st.title("Agente de IA")
st.subheader("Asistente BimBam")
 
api_key_env = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=api_key_env)
 
@st.cache_data
def cargar_toda_la_base_conocimiento():
    pdfs_objetivo = [
        "Guía de Tiempos y Costos de Envío de BimBam Buy.pdf",
        "Manual de Garantía de Productos de BimBam Buy.pdf",
        "Política de Reembolsos y Devoluciones de BimBam Buy.pdf",
        "Preguntas_Frecuentes_sobre_Métodos_de_Pago_de_BimBam_Buy",
        "Programa de Afiliados de BimBam Buy"
    ]
 
    texto_consolidado = ""
    archivos_leidos = []
 
    for pdf in pdfs_objetivo:
        if os.path.exists(pdf):
            with open(pdf, 'rb') as archivo:
                lector = PyPDF2.PdfReader(archivo)
                for pagina in lector.pages[10:30]:
                    texto_consolidado += pagina.extract_text() + "\n"
            archivos_leidos.append(pdf.split("—")[0].strip()) # Guardo nombre corto para mostrar
           
    return texto_consolidado, archivos_leidos
 
texto_contexto, lista_documentos = cargar_toda_la_base_conocimiento()
 
#st.sidebar.markdown("### Base de Conocimiento")
#if lista_documentos:
#    for doc in lista_documentos:
#        st.sidebar.write(f"{doc}")
#else:
#    st.sidebar.error("No se encontraron los PDF en la carpeta, cargue de nuevo la informacion.")
 
if "messages" not in st.session_state:
    st.session_state.messages = [
        
    ]
 
for msg in st.session_state.messages:
    with st.chat_message (msg["role"]):
        st.write(msg["content"])
 
if pregunta:= st.chat_input("Hazle una pregunta al Agente de Aprendizaje"):
    st.session_state.messages.append({"role": "user", "content": pregunta})
    with st.chat_message("user"):
        st.write(pregunta)
 
with st.chat_message("assistant"):
        with st.spinner("Consultando manuales internos..."):
            instruccion_sistema = """
            Eres un asistente de Aprendizaje para la empresa BimBam Buy especializado.
            Tu tarea es responder a las preguntas del usuario basándote ÚNICAMENTE en el contexto proporcionado en los PDF, no inventes nada ni saques informacion de internet.
            De ser necesario traduce el contenido de los pdf proporcionados y si lo requiere el usuario genera querys usando UNICAMENTE el contexto proporcionado.
           
            Reglas críticas:
            1. Si la respuesta no se puede deducir del contexto proporcionado, responde exactamente: "Lo siento, no tengo información sobre eso en mi base de conocimientos." No inventes nada.
            2. Sé profesional, directo, sumamente estructurado y técnico.
            3. Usa markdown (negritas, listas, bloques de código) para que tus respuestas sean legibles y limpias.
            #4. Si el usuario inicia una nueva conversación, salúdalo e indícale que escriba una pregunta para comenzar.
            """
           
            prompt_usuario = f"CONTEXTO DE LA EMPRESA:\n{texto_contexto}\n\nPREGUNTA:\n{pregunta}"
 
            try:
                # En Groq especificas un modelo open-source, como Llama 3 o Mixtral
                respuesta = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": instruccion_sistema},
                        {"role": "user", "content": prompt_usuario}
                    ],
                    temperature=0.1
                )
               
                # La ruta para extraer el texto de la respuesta en Groq es distinta
                texto_respuesta = respuesta.choices[0].message.content
               
                st.write(texto_respuesta)
                # Guardar respuesta en el historial
                st.session_state.messages.append({"role": "assistant", "content": texto_respuesta})
           
            except Exception as e:
                st.error(f"Ocurrió un error con la API de Groq: {e}")