# 🏥 Quiz de Medicina - Guía de Uso

## 📋 Descripción

Este proyecto incluye dos aplicaciones Streamlit principales:

1. **app.py** - Generador de Mapas de Conocimiento (mantiene la IA original)
2. **quiz_medicina.py** - Quiz Interactivo de Medicina (nueva funcionalidad)

---

## 🚀 Cómo Ejecutar

### Opción 1: Generador de Mapas de Conocimiento
```bash
streamlit run app.py
```

### Opción 2: Quiz de Medicina
```bash
streamlit run quiz_medicina.py
```

---

## 📖 Cómo Funciona el Quiz

### Paso 1: Ingresar un Tópico
- Ingresa un tema de medicina (ej: "Presión arterial", "Diabetes", "Infarto de miocardio", etc.)
- Haz clic en "✨ Generar Pregunta"

### Paso 2: Responder la Pregunta
- Se generará automáticamente una pregunta con **5 opciones de respuesta**
- Selecciona la opción que consideres correcta
- Haz clic en "🎯 Enviar Respuesta"

### Paso 3: Recibir Retroalimentación
- La IA calificará tu respuesta como **Correcta ❌ o Incorrecta ✅**
- Recibirás una explicación detallada
- Se mostrará tu puntuación acumulada
- Puedes continuar con "🔄 Siguiente Pregunta"

---

## ✨ Características del Quiz

✅ **Generación Automática de Preguntas**
- Las preguntas se generan dinámicamente usando IA
- 5 opciones de respuesta por pregunta
- Tópicos de medicina personalizables

✅ **Calificación Inteligente**
- Evaluación automática de respuestas
- Retroalimentación personalizada
- Explicación de conceptos médicos

✅ **Seguimiento de Progreso**
- Puntuación en tiempo real
- Historial de preguntas respondidas
- Revisión de aciertos y errores

✅ **Interfaz Visual Mejorada**
- Colores temáticos (verde para aciertos, rojo para errores)
- Emojis descriptivos
- Diseño responsivo

---

## 📊 Ejemplos de Tópicos

| Tópico | Ejemplo |
|--------|---------|
| 🫀 Cardiología | Infarto de miocardio, Arritmia, Hipertensión |
| 🧬 Endocrinología | Diabetes tipo 2, Hipertiroidismo, Hipoglucemia |
| 🫁 Neumología | Neumonía, Asma, EPOC |
| 🧠 Neurología | Accidente cerebrovascular, Epilepsia, Migraña |
| 🦴 Traumatología | Fractura de fémur, Luxación, Esguince |
| 👶 Pediatría | Otitis media, Croup, Dermatitis atópica |

---

## 🎯 Puntuación y Evaluación

- **Acierto**: +1 punto
- **Error**: Sin puntos, pero aprenderás con la retroalimentación
- El porcentaje se calcula automáticamente
- El historial persiste durante la sesión

---

## 💡 Consejos para Usar el Quiz

1. **Estudia antes**: Lee sobre el tópico antes de responder
2. **Revisa tus errores**: Lee las explicaciones para aprender
3. **Varía los tópicos**: Practica diferentes áreas de medicina
4. **Sé honesto**: No selecciones respuestas al azar, intenta razonar
5. **Repite**: Practica varias veces el mismo tópico para mejorar

---

## 🔧 Configuración Técnica

### Modelos Disponibles
- `llama-3.3-70b-versatile` (Recomendado - más potente)
- `llama-3.1-8b-instant` (Más rápido)
- `mixtral-8x7b-32768` (Alternativa)

### Requisitos
- Python 3.8+
- Streamlit
- Groq API
- LangChain
- Dotenv (para apikey.py)

---

## 📝 Notas Importantes

- ✅ El `app.py` (Generador de Mapas) **sigue funcionando igual**
- ✅ El `quiz_medicina.py` es **completamente independiente**
- ✅ Ambos usan la **misma IA y configuración**
- ⚠️ Necesitas una **API key válida de Groq** en `apikey.py`

---

## 🎓 Casos de Uso

### 1️⃣ Estudiante de Medicina
- Practica para exámenes
- Aprende conceptos médicos
- Refuerza áreas débiles

### 2️⃣ Profesional de Salud
- Manténte actualizado
- Practica diagnósticos
- Valida conocimientos

### 3️⃣ Educador
- Crea material interactivo
- Evaluaciones rápidas
- Retroalimentación automática

---

## ❓ Preguntas Frecuentes

**¿Puedo usar ambas aplicaciones a la vez?**
No, debes ejecutar una a la vez. Abre una terminal para cada una.

**¿Las preguntas se repiten?**
Es posible que se repitan tópicos similares, pero la IA las genera dinámicamente.

**¿Cómo guardo mis resultados?**
Los resultados se muestran en el historial durante la sesión. Toma capturas de pantalla para guardar.

**¿Funciona sin internet?**
No, requiere conexión con los servidores de Groq.

---

## 📸 Screenshots

Ver la sección de "Screenshots" en el reporte para ver ejemplos visuales de:
1. Pantalla inicial del Quiz
2. Pregunta generada con opciones
3. Resultado de la evaluación

---

## 🤝 Contribuciones

Este proyecto está diseñado para ser extendido. Puedes añadir:
- Más tópicos de medicina
- Diferentes tipos de preguntas
- Exportación de resultados
- Análisis de desempeño

---

**Creado con ❤️ usando Streamlit y Groq**
