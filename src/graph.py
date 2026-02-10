"""
Construcción y compilación del grafo LangGraph para el Email Polisher.
"""
from langgraph.graph import StateGraph, END

from .state import EmailState
from .nodes import draft_writer, reviewer, rewriter, should_continue


def create_email_polisher_graph():
    """
    Crea y compila el grafo del Email Polisher.
    
    Flujo del grafo:
    1. draft_writer: Genera el borrador inicial
    2. reviewer: Evalúa el borrador
    3. Decisión condicional:
       - Si aprobado o max iteraciones: END
       - Si no: rewriter -> volver a reviewer
    
    Returns:
        Grafo compilado listo para ejecutar
    """
    # Crear el grafo con el estado
    workflow = StateGraph(EmailState)
    
    # Agregar los nodos
    workflow.add_node("draft_writer", draft_writer)
    workflow.add_node("reviewer", reviewer)
    workflow.add_node("rewriter", rewriter)
    
    # Definir el punto de entrada
    workflow.set_entry_point("draft_writer")
    
    # Agregar edges
    # draft_writer -> reviewer
    workflow.add_edge("draft_writer", "reviewer")
    
    # reviewer -> decisión condicional
    workflow.add_conditional_edges(
        "reviewer",
        should_continue,
        {
            "rewrite": "rewriter",  # Si necesita mejora, ir al rewriter
            "end": END              # Si está aprobado o alcanzó max iteraciones, terminar
        }
    )
    
    # rewriter -> reviewer (ciclo de mejora)
    workflow.add_edge("rewriter", "reviewer")
    
    # Compilar el grafo
    app = workflow.compile()
    
    return app


def run_email_polisher(
    user_request: str,
    max_iterations: int = 3,
    model_name: str = "gemini-2.5-flash"
) -> EmailState:
    """
    Ejecuta el Email Polisher con una solicitud del usuario.
    
    Args:
        user_request: Instrucción informal del usuario
        max_iterations: Número máximo de iteraciones de mejora
        model_name: Nombre del modelo de Gemini a usar
        
    Returns:
        Estado final con el correo pulido
    """
    # Crear el grafo
    app = create_email_polisher_graph()
    
    # Estado inicial
    initial_state: EmailState = {
        "original_request": user_request,
        "current_draft": "",
        "review_feedback": "",
        "professionalism_score": 0,
        "empathy_score": 0,
        "grammar_score": 0,
        "is_approved": False,
        "iteration": 0,
        "max_iterations": max_iterations,
        "model_name": model_name,
        "history": [],
        "trace": [],
    }
    
    # Ejecutar el grafo
    print(f"\n🚀 Iniciando Email Polisher...")
    print(f"📋 Solicitud: {user_request}")
    print(f"🔢 Máximo de iteraciones: {max_iterations}\n")
    
    final_state = app.invoke(initial_state)
    
    print(f"\n✨ Proceso completado!")
    print(f"📧 Correo final generado con {final_state['iteration']} iteración(es)\n")
    
    return final_state
