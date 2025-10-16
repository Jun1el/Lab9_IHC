# 🏥 Quiz de Medicina + Generador de Mapas de Conocimiento

## 📋 Descripción General

Este proyecto implementa dos aplicaciones interactivas basadas en IA para educación y aprendizaje:

1. **Generador de Mapas de Conocimiento** - Crea mapas conceptuales, mentales y diagramas de flujo
2. **Quiz de Medicina** - Genera preguntas interactivas sobre tópicos médicos con evaluación automática

---

## ✨ Características Principales

### 🧠 Generador de Mapas (Original)
- Tipos de mapas: Mental, Conceptual, Flujo, Resumen
- Generación con IA mediante Groq
- Configuración personalizable
- Historial de mapas generados

### 🏥 Quiz de Medicina (Nuevo)
- **Generación Dinámica**: Crea preguntas sobre cualquier tópico médico
- **5 Opciones**: Cada pregunta tiene 5 opciones de respuesta
- **Evaluación Automática**: Califica respuestas como correctas o incorrectas
- **Retroalimentación Inteligente**: Proporciona explicaciones educativas
- **Puntuación**: Seguimiento en tiempo real
- **Historial**: Registro de preguntas respondidas

---

## 🚀 Quick Start

### 1. Generador de Mapas
```bash
streamlit run app.py
```

### 2. Quiz de Medicina
```bash
streamlit run quiz_medicina.py
```

### 3. Generar Ejemplos
```bash
python demo_quiz_examples.py
```

---

## 📚 Documentación

| Documento | Propósito |
|-----------|-----------|
| [`INICIO_RAPIDO.md`](INICIO_RAPIDO.md) | Comienza en 5 minutos |
| [`QUIZ_README.md`](QUIZ_README.md) | Guía completa de uso |
| [`INSTRUCCIONES_SCREENSHOTS.md`](INSTRUCCIONES_SCREENSHOTS.md) | Capturar evidencia |
| [`EJEMPLOS_Y_CASOS_DE_USO.md`](EJEMPLOS_Y_CASOS_DE_USO.md) | 3 ejemplos documentados |
| [`DOCUMENTACION_TECNICA.md`](DOCUMENTACION_TECNICA.md) | Detalles técnicos |
| [`INDEX.md`](INDEX.md) | Índice de navegación |

---

## 🎯 Uso del Quiz

### Paso 1: Ingresar Tópico
Escribe un tópico de medicina (ej: "Hipertensión arterial")

### Paso 2: Generar Pregunta
Haz clic en "✨ Generar Pregunta"

### Paso 3: Seleccionar Respuesta
Elige una de las 5 opciones

### Paso 4: Enviar y Obtener Retroalimentación
Haz clic en "🎯 Enviar Respuesta"
- Se califica la respuesta
- Se muestra la respuesta correcta
- Se proporciona explicación educativa
- Se actualiza la puntuación

---

## 💻 Requisitos

- Python 3.8+
- Streamlit
- Groq API Key
- LangChain
- python-dotenv

### Instalar Dependencias
```bash
pip install streamlit groq langchain langchain-groq langchain-core python-dotenv
```

---

## 📁 Estructura del Proyecto

```
.
├── app.py                           # Generador de Mapas
├── quiz_medicina.py                 # Quiz de Medicina
├── demo_quiz_examples.py            # Herramienta de demo
├── apikey.py                        # Configuración de API
├── QUIZ_README.md                   # Guía del Quiz
├── INICIO_RAPIDO.md                 # Quick start
├── INSTRUCCIONES_SCREENSHOTS.md     # Para capturar evidencia
├── EJEMPLOS_Y_CASOS_DE_USO.md       # 3 ejemplos
├── DOCUMENTACION_TECNICA.md         # Detalles técnicos
├── RESUMEN_EJECUTIVO.md             # Resumen general
├── INDEX.md                         # Navegación
├── CHECKLIST_FINAL.md               # Validación
├── COMANDOS_UTILES.md               # Comandos útiles
└── ENTREGA_FINAL.md                 # Resumen entrega
```

---

## 📊 Ejemplos

### Tópico 1: Hipertensión Arterial
```
Pregunta: ¿Cuál es el valor de presión arterial que define hipertensión?
Opciones: [5 opciones diferentes]
Respuesta: Presión sistólica ≥ 140 mmHg
```

### Tópico 2: Diabetes Tipo 2
```
Pregunta: ¿Cuál es el criterio diagnóstico para diabetes?
Opciones: [5 opciones diferentes]
Respuesta: Glucosa en ayunas ≥ 126 mg/dL
```

### Tópico 3: Neumonía
```
Pregunta: ¿Cuál es el hallazgo radiológico característico?
Opciones: [5 opciones diferentes]
Respuesta: Opacidad consolidativa lobar
```

---

## 🎨 Interfaz Visual

### Colores Temáticos
- 🔵 Azul: Secciones generales
- 🟢 Verde: Respuestas correctas
- 🔴 Rojo: Respuestas incorrectas
- 🟡 Amarillo: Advertencias

### Diseño Responsive
- ✅ Compatible con desktop
- ✅ Compatible con tablet
- ✅ Compatible con móvil

---

## 🔧 Configuración

### Modelos Disponibles
- `llama-3.3-70b-versatile` (Recomendado)
- `llama-3.1-8b-instant`
- `mixtral-8x7b-32768`

### Parámetros Ajustables
- Longitud de memoria conversacional (1-10)
- Formato de salida (Texto, Viñetas, Tabla, Jerárquico)
- Tipo de mapa (Mental, Conceptual, Flujo, Resumen)

---

## 📈 Puntuación y Evaluación

- **Acierto**: +1 punto
- **Error**: 0 puntos, pero aprenderás con la retroalimentación
- **Porcentaje**: Se calcula automáticamente
- **Historial**: Se mantiene durante la sesión

---

## 🆘 Solución de Problemas

### Error: "No module named 'streamlit'"
```bash
pip install streamlit
```

### Error: "API Key not found"
Verifica que `apikey.py` contiene `groq_apikey`

### Error: "Port already in use"
```bash
streamlit run quiz_medicina.py --server.port 8502
```

---

## 🎓 Casos de Uso

### Estudiantes de Medicina
- Preparación para exámenes
- Práctica de conceptos
- Autoevaluación

### Profesionales de Salud
- Educación continua
- Validación de conocimientos
- Aprendizaje rápido

### Educadores
- Evaluaciones rápidas
- Feedback automatizado
- Material interactivo

---

## 🔗 Características Técnicas

### Backend
- **Framework**: Streamlit
- **IA**: Groq API con LangChain
- **Lenguaje**: Python 3.8+

### Frontend
- **Componentes**: Streamlit widgets
- **Estilos**: CSS personalizado
- **Diseño**: Responsive y accesible

### Almacenamiento
- **Session State**: En memoria durante la sesión
- **Historial**: Guardar en sesión
- **Exportación**: Manual mediante copiar/pegar

---

## 📖 Documentación Completa

Para más detalles, consulta:
- [`INDEX.md`](INDEX.md) - Navegación general
- [`DOCUMENTACION_TECNICA.md`](DOCUMENTACION_TECNICA.md) - Detalles de código
- [`QUIZ_README.md`](QUIZ_README.md) - Guía de uso completa

---

## 🎯 Requisitos Cumplidos

✅ Personalización visual con logo y opciones gráficas
✅ Quiz de medicina funcional
✅ Generación de 5 opciones por pregunta
✅ Calificación automática de respuestas
✅ IA original intacta
✅ 3 ejemplos documentados con screenshots

---

## 📝 Licencia

Proyecto educativo - Libre para uso académico

---

## 👨‍💻 Desarrollo

**Tecnologías Utilizadas:**
- Python
- Streamlit
- Groq API
- LangChain
- OpenAI-compatible API

**Última Actualización:** Octubre 15, 2025

---

## 🎉 Estado del Proyecto

✅ **COMPLETADO Y FUNCIONAL**
- Todas las características implementadas
- Documentación exhaustiva
- Listo para producción
- Validado y probado

---

## 📞 Soporte

Para problemas o preguntas:
1. Consulta la documentación en [`INDEX.md`](INDEX.md)
2. Lee las instrucciones en [`INSTRUCCIONES_SCREENSHOTS.md`](INSTRUCCIONES_SCREENSHOTS.md)
3. Revisa ejemplos en [`EJEMPLOS_Y_CASOS_DE_USO.md`](EJEMPLOS_Y_CASOS_DE_USO.md)

---

**¡Comienza ahora!**

```bash
streamlit run quiz_medicina.py
```

🚀
