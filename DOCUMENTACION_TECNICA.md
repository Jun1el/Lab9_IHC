# 📚 DOCUMENTACIÓN TÉCNICA - QUIZ DE MEDICINA

## 🏗️ Arquitectura del Proyecto

### Estructura de Archivos

```
lab09-groq-streamlit-chat-v4/
│
├── app.py                          # ✅ Generador de Mapas (original, sin cambios)
├── quiz_medicina.py                # 🆕 Quiz de Medicina (nueva funcionalidad)
│
├── demo_quiz_examples.py           # 🆕 Script para generar ejemplos
│
├── apikey.py                       # Configuración de API key
├── Groq_Logo_v1.jpg               # Logo de Groq
│
├── QUIZ_README.md                 # 🆕 Guía de uso del Quiz
├── INSTRUCCIONES_SCREENSHOTS.md    # 🆕 Instrucciones para capturar pantallas
└── DOCUMENTACION_TECNICA.md       # 🆕 Este archivo

```

---

## 🔧 Componentes Principales del Quiz

### 1. **Generación de Preguntas** (`generar_pregunta_quiz()`)

```python
def generar_pregunta_quiz(topico, groq_api_key, model):
    """
    Genera una pregunta de quiz sobre un tópico de medicina.
    
    Entrada:
        - topico: str (ej: "Hipertensión arterial")
        - groq_api_key: str (clave API de Groq)
        - model: str (modelo de IA a usar)
    
    Salida: dict
        {
            "pregunta": "¿Cuál es...?",
            "opciones": ["Opción A", "Opción B", ...],
            "respuesta_correcta": "Opción X",
            "explicacion": "Porque..."
        }
    """
```

**Características:**
- ✅ Usa ChatGroq (LangChain) para generar preguntas
- ✅ Prompt especializado en medicina
- ✅ Respuesta en formato JSON estructurado
- ✅ Genera 5 opciones diferentes
- ✅ Incluye explicación médica

### 2. **Evaluación de Respuestas** (`evaluar_respuesta()`)

```python
def evaluar_respuesta(pregunta, respuesta_seleccionada, 
                      respuesta_correcta, groq_api_key, model):
    """
    Evalúa si la respuesta es correcta.
    
    Entrada:
        - pregunta: str
        - respuesta_seleccionada: str
        - respuesta_correcta: str
        - groq_api_key: str
        - model: str
    
    Salida: tuple
        (es_correcta: bool, feedback: str)
    """
```

**Características:**
- ✅ Compara respuesta seleccionada con la correcta
- ✅ Genera retroalimentación educativa personalizada
- ✅ Adapta el feedback al tipo de error
- ✅ Proporciona contexto médico

### 3. **Estado de Sesión** (Streamlit)

```python
if 'quiz_history' not in st.session_state:
    st.session_state.quiz_history = []      # Historial de preguntas
    st.session_state.current_quiz = None    # Pregunta actual
    st.session_state.score = 0              # Puntuación
    st.session_state.total_preguntas = 0    # Total de preguntas
    st.session_state.quiz_respondido = False # Estado de respuesta
```

---

## 🎨 Interfaz Visual

### Estilos CSS Personalizados

```css
/* Colores temáticos de medicina */
--primary-color: #1f77e0;       /* Azul médico */
--success-color: #51cf66;       /* Verde para aciertos */
--danger-color: #ff6b6b;        /* Rojo para errores */
--warning-color: #ffd43b;       /* Amarillo para advertencias */
```

### Componentes Visuales

| Componente | CSS | Uso |
|-----------|-----|-----|
| Header | `.title-container` | Título principal con gradiente |
| Pregunta | `.question-box` | Contenedor de la pregunta |
| Opciones | `.option-button` | Botones seleccionables |
| Correcto | `.correct-answer` | Fondo verde para respuesta correcta |
| Incorrecto | `.incorrect-answer` | Fondo rojo para respuesta incorrecta |
| Puntuación | `.score-box` | Caja con puntuación en gradiente |

---

## 🔄 Flujo del Quiz

```
┌─────────────────────────────────────────────┐
│    INICIO DEL QUIZ DE MEDICINA             │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│  1. Usuario ingresa tópico de medicina     │
│     Ej: "Hipertensión arterial"            │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│  2. IA genera pregunta + 5 opciones        │
│     mediante generar_pregunta_quiz()       │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│  3. Usuario selecciona una opción          │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│  4. Usuario envía respuesta                │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│  5. IA evalúa mediante evaluar_respuesta() │
└─────────────────┬───────────────────────────┘
                  │
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
    ✅ CORRECTO         ❌ INCORRECTO
    +1 punto           0 puntos
        │                   │
        └─────────┬─────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│  6. Mostrar resultado + retroalimentación  │
│     Actualizar puntuación                  │
│     Guardar en historial                   │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│  7. Preguntar: ¿Siguiente pregunta?        │
└─────────────────┬───────────────────────────┘
                  │
        ┌─────────┴─────────┐
        │                   │
    SÍ │                   │ NO
        │                   │
        ▼                   ▼
   Limpiar              Historial
   formulario           de sesión
        │                   │
        └─────────┬─────────┘
                  │
                  ▼
          Volver a paso 1
```

---

## 📊 Estructuras de Datos

### Objeto Quiz
```json
{
  "pregunta": "¿Cuál es el valor normal de presión arterial sistólica en un adulto?",
  "opciones": [
    "Menos de 100 mmHg",
    "Menos de 120 mmHg",
    "Entre 130-139 mmHg",
    "140 mmHg o más",
    "Mayor a 180 mmHg"
  ],
  "respuesta_correcta": "Menos de 120 mmHg",
  "explicacion": "La presión arterial normal es menor a 120/80 mmHg según las guías clínicas actuales."
}
```

### Elemento del Historial
```json
{
  "pregunta": "¿Cuál es...?",
  "respuesta_seleccionada": "Opción B",
  "respuesta_correcta": "Opción B",
  "es_correcta": true,
  "explicacion": "...",
  "feedback": "..."
}
```

---

## 🤖 Modelos de IA Disponibles

| Modelo | Velocidad | Potencia | Recomendación |
|--------|-----------|----------|---------------|
| `llama-3.3-70b-versatile` | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | ✅ Recomendado |
| `llama-3.1-8b-instant` | ⚡⚡⚡⚡ | ⭐⭐⭐ | Para respuestas rápidas |
| `mixtral-8x7b-32768` | ⚡⚡⚡ | ⭐⭐⭐⭐ | Alternativa buena |

---

## 💾 Gestión de Estado

### Variables de Sesión

```python
st.session_state = {
    'quiz_history': [],        # Lista de preguntas respondidas
    'current_quiz': None,      # Pregunta actual
    'respuesta_seleccionada': None,  # Opción seleccionada
    'quiz_respondido': False,  # Flag de respuesta enviada
    'score': 0,               # Puntos acumulados
    'total_preguntas': 0      # Preguntas respondidas
}
```

### Métodos Streamlit Usados

- `st.session_state`: Persistencia de datos durante la sesión
- `st.rerun()`: Recarga la aplicación (para actualizar UI)
- `st.spinner()`: Indicador de carga
- `st.button()`: Botones interactivos
- `st.text_input()`: Campo de texto
- `st.expander()`: Secciones expandibles
- `st.markdown()`: Contenido HTML personalizado

---

## 🔐 Seguridad

- ✅ API key almacenada en `apikey.py` (no visible en el código)
- ✅ Usa variables de entorno para credentials
- ✅ No se guardan datos sensibles
- ✅ Cada sesión es independiente

---

## ⚡ Optimización

### Técnicas Implementadas

1. **Prompts específicos**: Prompts optimizados para generar JSON válido
2. **Regex para parsing**: Extracción confiable de JSON
3. **Verbose=False**: Reduce salida de consola
4. **Caché de respuestas**: Historial almacenado en sesión
5. **Interfaz responsiva**: Adaptable a diferentes tamaños

---

## 🧪 Testeo

### Script de Demostración: `demo_quiz_examples.py`

**Funciones:**
- `generar_ejemplo_quiz(topico)`: Genera pregunta de ejemplo
- `evaluador_respuesta(...)`: Evalúa ejemplo
- `main()`: Crea 3 ejemplos y guarda en JSON

**Uso:**
```bash
python demo_quiz_examples.py
```

**Salida:**
- Imprime 3 ejemplos en consola
- Guarda `ejemplos_quiz.json` con los datos

---

## 📈 Métricas de Desempeño

### Puntuación
- Acierto: +1 punto
- Error: 0 puntos
- Porcentaje = (Aciertos / Total) * 100

### Almacenamiento
- Historial: Guardado en memoria de sesión
- Límite: Solo lo que quepa en RAM de la sesión

---

## 🐛 Manejo de Errores

```python
try:
    quiz_data = json.loads(json_match.group())
    return quiz_data
except Exception as e:
    st.error(f"Error al generar la pregunta: {str(e)}")
    return None
```

**Errores Capturados:**
- Fallos en API de Groq
- JSON inválido
- Tópico no especificado
- Problemas de conexión

---

## 📝 Convenciones de Código

- 🐍 **Python 3.8+**: Compatible con versiones recientes
- 📋 **Docstrings**: Todas las funciones documentadas
- 🎨 **Nombres claros**: Variables y funciones autoexplicativas
- 🔤 **Formato**: Sigue PEP 8
- 💬 **Comentarios**: Explicaciones donde es necesario

---

## 🔮 Mejoras Futuras

- [ ] Exportar resultados a PDF
- [ ] Análisis de debilidades por tópico
- [ ] Modo competencia entre usuarios
- [ ] Base de datos de preguntas
- [ ] Badges/Achievements
- [ ] Integración con LMS
- [ ] Múltiples idiomas
- [ ] Imágenes médicas en preguntas

---

## 📞 Dependencias

```
streamlit>=1.0.0
groq>=0.9.0
langchain>=0.1.0
langchain-groq>=0.1.0
langchain-core>=0.1.0
python-dotenv>=1.0.0
```

---

## ✅ Checklist de Funcionalidad

- [✅] Genera preguntas dinámicamente
- [✅] Crea 5 opciones diferentes
- [✅] Evalúa respuestas correctamente
- [✅] Proporciona retroalimentación
- [✅] Actualiza puntuación
- [✅] Mantiene historial
- [✅] Interfaz responsive
- [✅] Manejo de errores
- [✅] Estilos CSS personalizados
- [✅] Compatible con múltiples modelos

---

**Documento técnico completado** ✨
