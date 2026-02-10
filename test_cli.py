"""
Script de prueba CLI para el Email Polisher.
Muestra la traza ReAct + Chain of Thought completa.
"""
import os
from dotenv import load_dotenv
from src.graph import run_email_polisher

# Cargar variables de entorno
load_dotenv()

AGENT_ICONS = {
    "draft_writer": "📝 Redactor",
    "reviewer": "🔍 Revisor",
    "rewriter": "✏️  Reescritor",
    "router": "🔀 Router",
}


def print_trace(trace: list[dict]):
    """Imprime la traza ReAct completa de forma legible."""
    print("\n" + "=" * 70)
    print("🧠 TRAZA ReAct + Chain of Thought")
    print("=" * 70)
    
    for i, step in enumerate(trace, 1):
        agent = step.get("agent", "unknown")
        agent_label = AGENT_ICONS.get(agent, agent)
        iteration = step.get("iteration", "?")
        
        print(f"\n{'─' * 70}")
        print(f"  Paso {i} │ {agent_label} │ Iteración {iteration}")
        print(f"{'─' * 70}")
        
        # THOUGHT
        thought = step.get("thought", "")
        if thought:
            print(f"\n  💭 THOUGHT (Chain of Thought):")
            for line in thought.split("\n"):
                print(f"     {line}")
        
        # ACTION
        action = step.get("action", "")
        if action:
            print(f"\n  🎬 ACTION:")
            print(f"     {action}")
        
        # OBSERVATION
        observation = step.get("observation", "")
        if observation:
            print(f"\n  👁️  OBSERVATION:")
            print(f"     {observation}")
    
    print(f"\n{'═' * 70}")


def main():
    """Función principal del script CLI."""
    # Verificar API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("❌ Error: No se encontró GOOGLE_API_KEY en .env")
        print("Por favor, copia .env.example a .env y añade tu API key")
        return
    
    print("=" * 70)
    print("📧 Email Polisher - Prueba CLI con Traza ReAct + CoT")
    print("=" * 70)
    
    # Ejemplos de prueba
    ejemplos = [
        "Dile a mi jefe que no voy mañana porque estoy enfermo",
        "Avisa al equipo que la reunión de hoy se pospone para el viernes",
        "Pídele a María el reporte de ventas que me debe"
    ]
    
    print("\nEjemplos disponibles:")
    for i, ejemplo in enumerate(ejemplos, 1):
        print(f"{i}. {ejemplo}")
    
    print("\nSelecciona un ejemplo (1-3) o escribe tu propia instrucción:")
    user_input = input("> ").strip()
    
    # Determinar el texto a procesar
    if user_input in ["1", "2", "3"]:
        texto = ejemplos[int(user_input) - 1]
    elif user_input:
        texto = user_input
    else:
        print("❌ No se ingresó ningún texto")
        return
    
    print(f"\n📝 Procesando: {texto}\n")
    
    try:
        # Ejecutar el Email Polisher
        result = run_email_polisher(texto, max_iterations=3, model_name="gemini-2.5-flash")
        
        # Mostrar traza ReAct
        trace = result.get("trace", [])
        if trace:
            print_trace(trace)
        
        # Mostrar resultados
        print("\n" + "=" * 70)
        print("✨ CORREO FINAL")
        print("=" * 70)
        print(f"\n{result['current_draft']}\n")
        
        print("=" * 70)
        print("📊 PUNTUACIONES")
        print("=" * 70)
        print(f"  Profesionalismo: {result['professionalism_score']}/10")
        print(f"  Empatía:         {result['empathy_score']}/10")
        print(f"  Gramática:       {result['grammar_score']}/10")
        print(f"  Aprobado:        {'✅ Sí' if result['is_approved'] else '❌ No'}")
        print(f"  Iteraciones:     {result['iteration']}")
        print(f"  Pasos de traza:  {len(trace)}")
        
        if result.get('review_feedback'):
            print("\n" + "=" * 70)
            print("💡 FEEDBACK")
            print("=" * 70)
            print(f"  {result['review_feedback']}")
        
        print("\n" + "=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
