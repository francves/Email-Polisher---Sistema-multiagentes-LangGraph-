"""
Definición del estado del grafo para el Email Polisher.
Incluye soporte para traza ReAct (Reasoning + Acting) con Chain of Thought.
"""
from typing import TypedDict, Annotated
from operator import add


class TraceStep(TypedDict):
    """Un paso individual en la traza ReAct."""
    agent: str           # Nombre del agente: "draft_writer", "reviewer", "rewriter", "router"
    iteration: int       # Número de iteración
    thought: str         # Razonamiento CoT (Chain of Thought)
    action: str          # Acción ejecutada
    observation: str     # Resultado observado


class EmailState(TypedDict):
    """Estado compartido entre todos los nodos del grafo."""
    
    # Input original del usuario
    original_request: str
    
    # Borrador actual del correo
    current_draft: str
    
    # Feedback del revisor
    review_feedback: str
    
    # Puntuaciones de evaluación (1-10)
    professionalism_score: int
    empathy_score: int
    grammar_score: int
    
    # Control de flujo
    is_approved: bool
    iteration: int
    max_iterations: int
    
    # Configuración del modelo
    model_name: str
    
    # Historial de borradores (se agregan, no se reemplazan)
    history: Annotated[list[str], add]
    
    # Traza ReAct + CoT (se agregan, no se reemplazan)
    trace: Annotated[list[dict], add]
