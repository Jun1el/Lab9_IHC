import streamlit as st
import os
import json
import re
from groq import Groq
from apikey import groq_apikey

# Configurar API key
os.environ['GROQ_API_KEY'] = groq_apikey

from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate, HumanMessagePromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq

# Configurar página
st.set_page_config(
    page_title="🏥 Quiz de Medicina",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados
st.markdown("""
<style>
    :root {
        --primary-color: #1f77e0;
        --success-color: #51cf66;
        --danger-color: #ff6b6b;
        --warning-color: #ffd43b;
        --bg-color: #f8f9fa;
    }
    
    .main {
        background-color: var(--bg-color);
    }
    
    .title-container {
        text-align: center;
        padding: 20px;
        background: linear-gradient(135deg, #ff6b6b 0%, #d32f2f 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
    }
    
    .question-box {
        background: white;
        padding: 20px;
        border-left: 4px solid #1f77e0;
        border-radius: 5px;
        margin: 15px 0;
        color: #000000;
    }
    
    .question-box h3 {
        color: #000000;
        margin: 0;
        font-size: 18px;
        font-weight: bold;
    }
    
    .option-button {
        background: #e3f2fd;
        padding: 12px;
        border-radius: 5px;
        margin: 8px 0;
        border-left: 3px solid #1976d2;
        cursor: pointer;
    }
    
    .option-button:hover {
        background: #bbdefb;
    }
    
    .correct-answer {
        background: #c8e6c9 !important;
        border-left-color: #388e3c !important;
        color: #1b5e20;
    }
    
    .incorrect-answer {
        background: #ffcdd2 !important;
        border-left-color: #d32f2f !important;
        color: #b71c1c;
    }
    
    .feedback-box {
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    
    .feedback-correct {
        background: #c8e6c9;
        border-left: 4px solid #388e3c;
        color: #1b5e20;
    }
    
    .feedback-incorrect {
        background: #ffcdd2;
        border-left: 4px solid #d32f2f;
        color: #b71c1c;
    }
    
    .score-box {
        background: linear-gradient(135deg, #51cf66 0%, #2f9e44 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 20px;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)


def generar_pregunta_quiz(topico, groq_api_key, model):
    """
    Genera una pregunta de quiz sobre un tópico de medicina con 5 opciones.
    Retorna: {pregunta, opciones, respuesta_correcta, explicacion}
    """
    
    groq_chat = ChatGroq(
        groq_api_key=groq_api_key,
        model_name=model
    )
    
    prompt_template = ChatPromptTemplate.from_messages([
        SystemMessage(
            content="""Eres un experto en medicina. Genera una pregunta de opción múltiple sobre el tópico indicado.
            
IMPORTANTE: Responde EXACTAMENTE en este formato JSON (sin explicaciones adicionales):
{
    "pregunta": "Tu pregunta aquí",
    "opciones": ["Opción A", "Opción B", "Opción C", "Opción D", "Opción E"],
    "respuesta_correcta": "Opción correcta (una de las 5)",
    "explicacion": "Breve explicación de por qué es correcta"
}"""
        ),
        HumanMessagePromptTemplate.from_template("Genera una pregunta de medicina sobre: {tema}")
    ])
    
    chain = LLMChain(llm=groq_chat, prompt=prompt_template, verbose=False)
    
    try:
        response = chain.predict(tema=topico)
        # Extraer JSON de la respuesta
        json_match = re.search(r'\{.*\}', response, re.DOTALL)
        if json_match:
            quiz_data = json.loads(json_match.group())
            return quiz_data
        else:
            st.error("No se pudo generar una pregunta válida. Intenta de nuevo.")
            return None
    except Exception as e:
        st.error(f"Error al generar la pregunta: {str(e)}")
        return None


def evaluar_respuesta(pregunta, respuesta_seleccionada, respuesta_correcta, groq_api_key, model):
    """
    Evalúa si la respuesta es correcta y proporciona retroalimentación.
    """
    
    groq_chat = ChatGroq(
        groq_api_key=groq_api_key,
        model_name=model
    )
    
    es_correcta = respuesta_seleccionada == respuesta_correcta
    
    prompt_template = ChatPromptTemplate.from_messages([
        SystemMessage(
            content="""Eres un tutor médico experto. Proporciona retroalimentación clara y educativa sobre la respuesta del estudiante.
            
Formato: Responde en 2-3 líneas de forma concisa."""
        ),
        HumanMessagePromptTemplate.from_template("""
Pregunta: {pregunta}
Respuesta seleccionada: {respuesta_seleccionada}
Respuesta correcta: {respuesta_correcta}
¿Es correcta? {es_correcta}

Proporciona retroalimentación educativa."""
        )
    ])
    
    chain = LLMChain(llm=groq_chat, prompt=prompt_template, verbose=False)
    
    feedback = chain.predict(
        pregunta=pregunta,
        respuesta_seleccionada=respuesta_seleccionada,
        respuesta_correcta=respuesta_correcta,
        es_correcta="Sí" if es_correcta else "No"
    )
    
    return es_correcta, feedback


def main():
    # Header personalizado
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("""
        <div class="title-container">
            <h1>🏥 Quiz de Medicina</h1>
            <p style="font-size: 16px; margin-top: 10px;">Demuestra tu conocimiento médico</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        try:
            st.image('Groq_Logo_v1.jpg', width=100)
        except:
            pass
    
    st.divider()
    
    # Configuración en sidebar
    st.sidebar.markdown("### ⚙️ Configuración del Quiz")
    model = st.sidebar.selectbox(
        '🤖 Escoja un Modelo',
        ['llama-3.3-70b-versatile', 'llama-3.1-8b-instant', 'mixtral-8x7b-32768']
    )
    
    st.sidebar.divider()
    st.sidebar.info("💡 **Cómo funciona:**\n\n1. Ingresa un tópico de medicina\n2. Se genera una pregunta con 5 opciones\n3. Selecciona tu respuesta\n4. La IA califica y proporciona retroalimentación")
    
    # Inicializar estado de sesión
    if 'quiz_history' not in st.session_state:
        st.session_state.quiz_history = []
    if 'current_quiz' not in st.session_state:
        st.session_state.current_quiz = None
    if 'respuesta_seleccionada' not in st.session_state:
        st.session_state.respuesta_seleccionada = None
    if 'quiz_respondido' not in st.session_state:
        st.session_state.quiz_respondido = False
    if 'score' not in st.session_state:
        st.session_state.score = 0
    if 'total_preguntas' not in st.session_state:
        st.session_state.total_preguntas = 0
    
    groq_api_key = os.environ['GROQ_API_KEY']
    
    # ===================== ÁREA PRINCIPAL =====================
    
    # Sección para ingresar tópico
    st.markdown("### 📚 Selecciona un Tópico de Medicina")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        topico = st.text_input(
            "Ingresa el tópico:",
            placeholder="Ej: Presión arterial, Diabetes, Infarto de miocardio, Fractura, etc.",
            label_visibility="collapsed"
        )
    
    with col2:
        generar_button = st.button("✨ Generar Pregunta", use_container_width=True)
    
    # Generar nueva pregunta
    if generar_button and topico:
        with st.spinner("🔄 Generando pregunta..."):
            quiz = generar_pregunta_quiz(topico, groq_api_key, model)
            if quiz:
                st.session_state.current_quiz = quiz
                st.session_state.respuesta_seleccionada = None
                st.session_state.quiz_respondido = False
                st.rerun()
    
    # Mostrar pregunta actual
    if st.session_state.current_quiz:
        quiz = st.session_state.current_quiz
        
        st.markdown("### ❓ Pregunta")
        st.markdown(f"""
        <div class="question-box">
            <h3>{quiz['pregunta']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Mostrar opciones
        st.markdown("### 📋 Opciones")
        
        # Crear columnas para las opciones
        selected_option = None
        
        for i, opcion in enumerate(quiz['opciones']):
            col1, col2 = st.columns([20, 1])
            
            with col1:
                if st.button(
                    f"{'✓ ' if st.session_state.respuesta_seleccionada == opcion else ''}{opcion}",
                    key=f"option_{i}",
                    use_container_width=True
                ):
                    st.session_state.respuesta_seleccionada = opcion
                    selected_option = opcion
        
        # Mostrar resultado si se ha respondido
        if st.session_state.respuesta_seleccionada and not st.session_state.quiz_respondido:
            st.divider()
            
            # Evaluar respuesta
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown("### Opción Seleccionada")
                st.write(f"**{st.session_state.respuesta_seleccionada}**")
            
            with col2:
                if st.button("🎯 Enviar Respuesta", use_container_width=True, key="submit"):
                    with st.spinner("📊 Evaluando respuesta..."):
                        es_correcta, feedback = evaluar_respuesta(
                            quiz['pregunta'],
                            st.session_state.respuesta_seleccionada,
                            quiz['respuesta_correcta'],
                            groq_api_key,
                            model
                        )
                        
                        st.session_state.quiz_respondido = True
                        
                        if es_correcta:
                            st.session_state.score += 1
                        st.session_state.total_preguntas += 1
                        
                        # Guardar en historial
                        st.session_state.quiz_history.append({
                            'pregunta': quiz['pregunta'],
                            'respuesta_seleccionada': st.session_state.respuesta_seleccionada,
                            'respuesta_correcta': quiz['respuesta_correcta'],
                            'es_correcta': es_correcta,
                            'explicacion': quiz['explicacion'],
                            'feedback': feedback
                        })
                        
                        st.rerun()
        
        # Mostrar retroalimentación
        if st.session_state.quiz_respondido:
            st.divider()
            st.markdown("### 📊 Resultado")
            
            # Obtener último resultado del historial
            ultimo_resultado = st.session_state.quiz_history[-1]
            es_correcta = ultimo_resultado['es_correcta']
            
            if es_correcta:
                st.markdown("""
                <div class="feedback-box feedback-correct">
                    <h3>✅ ¡CORRECTO!</h3>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="feedback-box feedback-incorrect">
                    <h3>❌ Respuesta Incorrecta</h3>
                    <p><strong>Respuesta correcta:</strong> {ultimo_resultado['respuesta_correcta']}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Explicación
            st.markdown("### 💡 Explicación")
            col1, col2 = st.columns(2)
            with col1:
                st.write("**Del tema:**")
                st.info(ultimo_resultado['explicacion'])
            
            with col2:
                st.write("**Retroalimentación personalizada:**")
                st.info(ultimo_resultado['feedback'])
            
            # Mostrar puntuación
            st.markdown("### 📈 Puntuación")
            st.markdown(f"""
            <div class="score-box">
                Aciertos: {st.session_state.score} / {st.session_state.total_preguntas}
                ({int((st.session_state.score / st.session_state.total_preguntas * 100))}%)
            </div>
            """, unsafe_allow_html=True)
            
            # Botón para nueva pregunta
            if st.button("🔄 Siguiente Pregunta", use_container_width=True, key="next"):
                st.session_state.current_quiz = None
                st.session_state.respuesta_seleccionada = None
                st.session_state.quiz_respondido = False
                st.rerun()
    
    # Historial de preguntas
    st.divider()
    
    if st.session_state.quiz_history:
        st.markdown("### 📚 Historial de Preguntas")
        
        for i, resultado in enumerate(st.session_state.quiz_history, 1):
            icono = "✅" if resultado['es_correcta'] else "❌"
            with st.expander(f"{icono} Pregunta {i}: {resultado['pregunta'][:60]}..."):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write("**Tu respuesta:**")
                    if resultado['es_correcta']:
                        st.success(resultado['respuesta_seleccionada'])
                    else:
                        st.error(resultado['respuesta_seleccionada'])
                
                with col2:
                    st.write("**Respuesta correcta:**")
                    st.success(resultado['respuesta_correcta'])
                
                st.write("**Explicación:**")
                st.info(resultado['explicacion'])
                
                st.write("**Retroalimentación:**")
                st.info(resultado['feedback'])


if __name__ == "__main__":
    main()
