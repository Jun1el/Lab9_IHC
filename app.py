
import streamlit as st
import os
from groq import Groq
import random
from apikey import groq_apikey
# hacemos que pueda leerse en nuestro programa
os.environ['GROQ_API_KEY']= groq_apikey

from langchain.chains import ConversationChain, LLMChain
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
)
from langchain_core.messages import SystemMessage
from langchain.chains.conversation.memory import ConversationBufferWindowMemory
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate

# Configurar página de Streamlit
st.set_page_config(
    page_title=" Generador de Mapas de Conocimiento",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados
st.markdown("""
<style>
    :root {
        --primary-color: #1f77e0;
        --secondary-color: #ff6b6b;
        --tertiary-color: #51cf66;
        --bg-color: #f8f9fa;
    }
    
    .main {
        background-color: var(--bg-color);
    }
    
    .title-container {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #1f77e0 0%, #0d47a1 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
    }
    
    .subtitle {
        color: #555;
        font-size: 16px;
        margin-top: 10px;
    }
    
    .map-section {
        background: white;
        padding: 15px;
        border-left: 4px solid #1f77e0;
        border-radius: 5px;
        margin: 10px 0;
    }
    
    .concept-box {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        padding: 10px;
        border-radius: 5px;
        margin: 5px 0;
        border-left: 3px solid #1976d2;
    }
</style>
""", unsafe_allow_html=True)


def main():
    """
    Generador de Mapas de Conocimiento con Groq.
    Esta función es el punto de entrada principal de la aplicación.
    """
    
    # Conseguimos la API key de groq
    groq_api_key = os.environ['GROQ_API_KEY']

    # Header personalizado con logo
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("""
        <div class="title-container">
            <h1>🧠 Generador de Mapas de Conocimiento</h1>
            <p class="subtitle">Aprende de manera estructurada con IA</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Mostrar logo de Groq en esquina
    with col2:
        st.markdown("### 🚀 Powered by Groq")

    st.divider()

    # ===================== BARRA LATERAL (SIDEBAR) =====================
    st.sidebar.markdown("### ⚙️ Configuración")
    
    # Selector de tipo de mapa
    map_type = st.sidebar.radio(
        "📊 Tipo de Mapa de Conocimiento:",
        ["🗺️ Mapa Mental", "📐 Mapa Conceptual", "🔄 Diagrama de Flujo", "📚 Resumen Estructurado"]
    )
    
    # Prompt del sistema mejorado
    system_prompt = st.sidebar.text_area(
        "💭 Prompt del Sistema:",
        value="Eres un experto en crear mapas de conocimiento. Estructura la información de manera jerárquica, clara y didáctica. Utiliza viñetas, categorías y conexiones lógicas.",
        height=100
    )
    
    # Selector de modelo
    model = st.sidebar.selectbox(
        '🤖 Escoja un Modelo',
        ['llama-3.3-70b-versatile', 'llama-3.1-8b-instant', 'llama3-groq-70b-8192-tool-use-preview', 'mixtral-8x7b-32768']
    )
    
    # Control de memoria conversacional
    conversational_memory_length = st.sidebar.slider(
        '💾 Memoria Conversacional:', 
        1, 10, value=5
    )
    
    # Opciones de formato de salida
    output_format = st.sidebar.selectbox(
        "📋 Formato de Salida:",
        ["Texto Estructurado", "Viñetas", "Tabla", "Formato Jerárquico"]
    )

    st.sidebar.divider()
    st.sidebar.info("🚀 Powered by Groq\n\nGenera mapas de conocimiento de forma rápida y eficiente.")

    # ===================== ÁREA PRINCIPAL =====================
    
    memory = ConversationBufferWindowMemory(k=conversational_memory_length, memory_key="chat_history", return_messages=True)

    # Input del usuario
    st.markdown("### 📝 Tema a Mapear")
    user_question = st.text_input(
        "Ingresa el tema del que deseas crear un mapa de conocimiento:",
        placeholder="Ej: Historia del Perú, Fotosíntesis, Revolución Industrial..."
    )

    # variable de estado de la sesion
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    else:
        for message in st.session_state.chat_history:
            memory.save_context(
                {'input': message['human']},
                {'output': message['AI']}
            )

    # Inicializar el objeto para chat de Groq con Langchain 
    groq_chat = ChatGroq(
            groq_api_key=groq_api_key, 
            model_name=model
    )

    # Si el Usuario Hizo Una pregunta
    if user_question:
        # Adaptar el prompt del sistema según el tipo de mapa
        adapted_prompt = system_prompt
        
        if "Mapa Mental" in map_type:
            adapted_prompt += "\n\nFormato: Crea un mapa mental jerárquico con ideas principales, secundarias y conceptos relacionados."
        elif "Mapa Conceptual" in map_type:
            adapted_prompt += "\n\nFormato: Muestra conceptos clave conectados por relaciones y palabras de enlace."
        elif "Diagrama de Flujo" in map_type:
            adapted_prompt += "\n\nFormato: Organiza los temas en un flujo de pasos secuenciales o procesos."
        elif "Resumen Estructurado" in map_type:
            adapted_prompt += "\n\nFormato: Estructura en secciones temáticas principales con subsecciones."

        # Construir una plantilla ChatPromptTemplate
        prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(content=adapted_prompt),
                MessagesPlaceholder(variable_name="chat_history"),
                HumanMessagePromptTemplate.from_template("{human_input}"),
            ]
        )

        # Crear una cadena de conversacion usando LLMChain 
        conversation = LLMChain(
            llm=groq_chat,
            prompt=prompt,
            verbose=False,
            memory=memory,
        )
        
        # Mostrar indicador de procesamiento
        with st.spinner("🔄 Generando mapa de conocimiento..."):
            # La respuesta del chatbot
            response = conversation.predict(human_input=user_question)
        
        message = {'human': user_question, 'AI': response}
        st.session_state.chat_history.append(message)
        
        # Mostrar resultado
        st.markdown("### 🎯 Mapa de Conocimiento Generado")
        st.write(response)
        
        # Opciones adicionales
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("📋 Copiar"):
                st.success("✅ Copiado al portapapeles (copiar manualmente)")
        with col2:
            if st.button("💾 Guardar"):
                st.success("✅ Función de guardado en desarrollo")
        with col3:
            if st.button("🔄 Regenerar"):
                st.rerun()

    # Mostrar historial
    st.divider()
    if st.session_state.chat_history:
        st.markdown("### 📚 Historial de Mapas")
        for i, message in enumerate(st.session_state.chat_history, 1):
            with st.expander(f"Mapa {i}: {message['human'][:50]}..."):
                st.write(message['AI'])

if __name__ == "__main__":
    main()





