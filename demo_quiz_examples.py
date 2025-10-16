"""
Script para generar ejemplos de Quiz de Medicina
Ejecutar con: python demo_quiz_examples.py
"""

import json
import os
from groq import Groq
from apikey import groq_apikey
import re

os.environ['GROQ_API_KEY'] = groq_apikey

def generar_ejemplo_quiz(topico):
    """Genera un ejemplo de pregunta de quiz"""
    
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    system_prompt = """Eres un experto en medicina. Genera una pregunta de opción múltiple sobre el tópico indicado.

IMPORTANTE: Responde EXACTAMENTE en este formato JSON (sin explicaciones adicionales):
{
    "pregunta": "Tu pregunta aquí",
    "opciones": ["Opción A", "Opción B", "Opción C", "Opción D", "Opción E"],
    "respuesta_correcta": "Opción correcta (una de las 5)",
    "explicacion": "Breve explicación de por qué es correcta"
}"""
    
    user_message = f"Genera una pregunta de medicina sobre: {topico}"
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=1024,
        )
        
        response_text = response.choices[0].message.content
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        
        if json_match:
            quiz_data = json.loads(json_match.group())
            return quiz_data
        else:
            print(f"Error: No se pudo extraer JSON de la respuesta")
            return None
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def evaluador_respuesta(pregunta, respuesta, respuesta_correcta, topico):
    """Evalúa una respuesta y proporciona retroalimentación"""
    
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    
    es_correcta = respuesta == respuesta_correcta
    
    system_prompt = """Eres un tutor médico experto. Proporciona retroalimentación clara y educativa.
Responde en 2-3 líneas de forma concisa."""
    
    user_message = f"""Pregunta: {pregunta}
Respuesta seleccionada: {respuesta}
Respuesta correcta: {respuesta_correcta}
¿Es correcta? {'Sí' if es_correcta else 'No'}

Proporciona retroalimentación educativa sobre esta respuesta de medicina."""
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=500,
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return "Error al generar retroalimentación"


def main():
    print("="*80)
    print("🏥 GENERADOR DE EJEMPLOS PARA QUIZ DE MEDICINA")
    print("="*80)
    print()
    
    # Tres tópicos de ejemplo
    topicos = [
        "Hipertensión arterial",
        "Diabetes tipo 2",
        "Neumonía adquirida en la comunidad"
    ]
    
    ejemplos = []
    
    for idx, topico in enumerate(topicos, 1):
        print(f"\n{'='*80}")
        print(f"📋 EJEMPLO {idx}: {topico.upper()}")
        print(f"{'='*80}\n")
        
        print(f"🔄 Generando pregunta sobre: {topico}...")
        quiz = generar_ejemplo_quiz(topico)
        
        if quiz:
            print(f"\n✅ Pregunta generada exitosamente\n")
            
            # Mostrar pregunta
            print(f"PREGUNTA:")
            print(f"-" * 70)
            print(f"{quiz['pregunta']}\n")
            
            # Mostrar opciones
            print(f"OPCIONES:")
            print(f"-" * 70)
            for i, opcion in enumerate(quiz['opciones'], 1):
                print(f"  {i}. {opcion}")
            print()
            
            # Respuesta correcta
            print(f"RESPUESTA CORRECTA:")
            print(f"-" * 70)
            print(f"{quiz['respuesta_correcta']}\n")
            
            # Explicación médica
            print(f"EXPLICACIÓN MÉDICA:")
            print(f"-" * 70)
            print(f"{quiz['explicacion']}\n")
            
            # Simular una respuesta incorrecta y una correcta para mostrar feedback
            respuestas_ejemplo = [
                {"respuesta": quiz['opciones'][0], "tipo": "posible_error"},
                {"respuesta": quiz['respuesta_correcta'], "tipo": "respuesta_correcta"}
            ]
            
            print(f"EVALUACIÓN DE RESPUESTAS:")
            print(f"-" * 70)
            
            for resp_ej in respuestas_ejemplo:
                respuesta = resp_ej['respuesta']
                es_correcta = respuesta == quiz['respuesta_correcta']
                
                print(f"\n📝 Si el estudiante responde: \"{respuesta}\"")
                print(f"   ¿Correcto? {'✅ SÍ' if es_correcta else '❌ NO'}\n")
                
                print(f"   Generando retroalimentación...")
                feedback = evaluador_respuesta(
                    quiz['pregunta'],
                    respuesta,
                    quiz['respuesta_correcta'],
                    topico
                )
                
                print(f"   💬 Retroalimentación de la IA:")
                for linea in feedback.split('\n'):
                    if linea.strip():
                        print(f"      {linea}")
                print()
            
            # Guardar en lista de ejemplos
            ejemplos.append({
                "numero": idx,
                "topico": topico,
                "quiz": quiz
            })
        
        else:
            print(f"❌ Error al generar el ejemplo {idx}\n")
    
    # Generar reporte en JSON
    print(f"\n{'='*80}")
    print("💾 GUARDANDO EJEMPLOS...")
    print(f"{'='*80}\n")
    
    with open("ejemplos_quiz.json", "w", encoding="utf-8") as f:
        json.dump(ejemplos, f, ensure_ascii=False, indent=2)
    
    print("✅ Ejemplos guardados en: ejemplos_quiz.json")
    print(f"✅ Total de ejemplos generados: {len(ejemplos)}")
    print()
    print("📋 Puedes usar estos ejemplos para tu reporte con screenshots")
    print()


if __name__ == "__main__":
    main()
