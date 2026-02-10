"""
Funciones de los nodos del grafo para el Email Polisher.
Implementa patrón ReAct (Reasoning + Acting) con Chain of Thought.

Cada nodo:
  1. Envía prompt ReAct al LLM
  2. Parsea la respuesta en THOUGHT / ACTION / RESULT
  3. Registra el paso en la traza
"""
import json
import re
from typing import Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field

from .state import EmailState, TraceStep
from .prompts import DRAFT_WRITER_PROMPT, REVIEWER_PROMPT, REWRITER_PROMPT


class ReviewResult(BaseModel):
    """Modelo de datos para el resultado de la revisión."""
    professionalism_score: int = Field(..., ge=1, le=10)
    empathy_score: int = Field(..., ge=1, le=10)
    grammar_score: int = Field(..., ge=1, le=10)
    feedback: str
    is_approved: bool


def create_llm(model_name: str = "gemini-2.5-flash", temperature: float = 0.7) -> ChatGoogleGenerativeAI:
    """Crea una instancia del LLM de Google Gemini."""
    return ChatGoogleGenerativeAI(
        model=model_name,
        temperature=temperature,
    )


def parse_react_response(response_text: str) -> dict[str, str]:
    """
    Parsea una respuesta en formato ReAct (THOUGHT / ACTION / RESULT).
    
    Args:
        response_text: Texto completo de la respuesta del LLM
        
    Returns:
        Diccionario con claves 'thought', 'action', 'result'
    """
    thought = ""
    action = ""
    result = ""
    
    # Extraer THOUGHT
    thought_match = re.search(
        r'THOUGHT:\s*(.*?)(?=\nACTION:)',
        response_text,
        re.DOTALL | re.IGNORECASE
    )
    if thought_match:
        thought = thought_match.group(1).strip()
    
    # Extraer ACTION
    action_match = re.search(
        r'ACTION:\s*(.*?)(?=\nRESULT:)',
        response_text,
        re.DOTALL | re.IGNORECASE
    )
    if action_match:
        action = action_match.group(1).strip()
    
    # Extraer RESULT (todo lo que viene después de RESULT:)
    result_match = re.search(
        r'RESULT:\s*(.*)',
        response_text,
        re.DOTALL | re.IGNORECASE
    )
    if result_match:
        result = result_match.group(1).strip()
    
    # Fallback: si no se pudo parsear el formato ReAct, usar la respuesta completa
    if not thought and not result:
        result = response_text.strip()
        thought = "(El agente no proporcionó razonamiento explícito)"
        action = "(Acción implícita)"
    
    return {
        "thought": thought,
        "action": action,
        "result": result,
    }


def create_trace_step(agent: str, iteration: int, thought: str, action: str, observation: str) -> dict:
    """Crea un paso de traza ReAct."""
    return {
        "agent": agent,
        "iteration": iteration,
        "thought": thought,
        "action": action,
        "observation": observation,
    }


# =============================================================================
# NODO: Draft Writer (Redactor)
# =============================================================================

def draft_writer(state: EmailState) -> dict[str, Any]:
    """
    Nodo que genera el primer borrador del correo.
    Usa razonamiento ReAct + CoT para explicar sus decisiones.
    """
    print("📝 Redactor: Generando borrador inicial...")
    
    model_name = state.get("model_name", "gemini-2.5-flash")
    llm = create_llm(model_name=model_name)
    
    prompt = DRAFT_WRITER_PROMPT.format(
        original_request=state["original_request"]
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    raw_response = response.content.strip()
    
    # Parsear respuesta ReAct
    react = parse_react_response(raw_response)
    draft = react["result"]
    
    print(f"   💭 Thought: {react['thought'][:100]}...")
    print(f"   🎬 Action: {react['action']}")
    
    # Incrementar iteración
    iteration = state.get("iteration", 0) + 1
    
    # Crear paso de traza
    trace_step = create_trace_step(
        agent="draft_writer",
        iteration=iteration,
        thought=react["thought"],
        action=react["action"],
        observation=f"Borrador generado ({len(draft)} caracteres)"
    )
    
    return {
        "current_draft": draft,
        "iteration": iteration,
        "history": [draft],
        "trace": [trace_step],
    }


# =============================================================================
# NODO: Reviewer (Revisor)
# =============================================================================

def reviewer(state: EmailState) -> dict[str, Any]:
    """
    Nodo que evalúa el borrador actual y proporciona feedback.
    Usa razonamiento ReAct + CoT para justificar su evaluación.
    """
    print(f"🔍 Revisor: Evaluando borrador (iteración {state['iteration']})...")
    
    model_name = state.get("model_name", "gemini-2.5-flash")
    llm = create_llm(model_name=model_name, temperature=0.3)
    
    prompt = REVIEWER_PROMPT.format(
        current_draft=state["current_draft"],
        original_request=state["original_request"]
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    raw_response = response.content.strip()
    
    # Parsear respuesta ReAct
    react = parse_react_response(raw_response)
    
    print(f"   💭 Thought: {react['thought'][:100]}...")
    print(f"   🎬 Action: {react['action']}")
    
    # Parsear JSON del RESULT
    result_text = react["result"]
    try:
        # Limpiar posibles bloques markdown del JSON
        if "```json" in result_text:
            start = result_text.find("```json") + 7
            end = result_text.find("```", start)
            result_text = result_text[start:end].strip()
        elif "```" in result_text:
            start = result_text.find("```") + 3
            end = result_text.find("```", start)
            result_text = result_text[start:end].strip()
        
        review_data = json.loads(result_text)
        review = ReviewResult(**review_data)
        
        observation = (
            f"Profesionalismo: {review.professionalism_score}/10 | "
            f"Empatia: {review.empathy_score}/10 | "
            f"Gramatica: {review.grammar_score}/10 | "
            f"Aprobado: {'SI' if review.is_approved else 'NO'}"
        )
        
        print(f"   📊 {observation}")
        
        # Crear paso de traza
        trace_step = create_trace_step(
            agent="reviewer",
            iteration=state["iteration"],
            thought=react["thought"],
            action=react["action"],
            observation=observation
        )
        
        return {
            "review_feedback": review.feedback,
            "professionalism_score": review.professionalism_score,
            "empathy_score": review.empathy_score,
            "grammar_score": review.grammar_score,
            "is_approved": review.is_approved,
            "trace": [trace_step],
        }
    except (json.JSONDecodeError, Exception) as e:
        print(f"   ⚠️  Error al parsear JSON: {e}")
        print(f"   Respuesta RESULT: {result_text[:200]}...")
        
        observation = f"Error de parseo JSON: {str(e)[:80]}. Usando fallback scores=5"
        
        trace_step = create_trace_step(
            agent="reviewer",
            iteration=state["iteration"],
            thought=react["thought"],
            action=react["action"],
            observation=observation
        )
        
        return {
            "review_feedback": "El correo necesita mejoras generales en estructura y claridad.",
            "professionalism_score": 5,
            "empathy_score": 5,
            "grammar_score": 5,
            "is_approved": False,
            "trace": [trace_step],
        }


# =============================================================================
# NODO: Rewriter (Reescritor)
# =============================================================================

def rewriter(state: EmailState) -> dict[str, Any]:
    """
    Nodo que reescribe el borrador basándose en el feedback del revisor.
    Usa razonamiento ReAct + CoT para explicar las mejoras.
    """
    print("✏️  Reescritor: Mejorando borrador basado en feedback...")
    
    model_name = state.get("model_name", "gemini-2.5-flash")
    llm = create_llm(model_name=model_name)
    
    prompt = REWRITER_PROMPT.format(
        current_draft=state["current_draft"],
        review_feedback=state["review_feedback"],
        professionalism_score=state["professionalism_score"],
        empathy_score=state["empathy_score"],
        grammar_score=state["grammar_score"],
        original_request=state["original_request"]
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    raw_response = response.content.strip()
    
    # Parsear respuesta ReAct
    react = parse_react_response(raw_response)
    improved_draft = react["result"]
    
    print(f"   💭 Thought: {react['thought'][:100]}...")
    print(f"   🎬 Action: {react['action']}")
    
    # Crear paso de traza
    trace_step = create_trace_step(
        agent="rewriter",
        iteration=state["iteration"],
        thought=react["thought"],
        action=react["action"],
        observation=f"Borrador mejorado ({len(improved_draft)} caracteres)"
    )
    
    return {
        "current_draft": improved_draft,
        "history": [improved_draft],
        "trace": [trace_step],
    }


# =============================================================================
# DECISIÓN: Should Continue (Router)
# =============================================================================

def should_continue(state: EmailState) -> str:
    """
    Función de decisión que determina si continuar iterando o terminar.
    Registra el razonamiento de la decisión en la traza.
    """
    is_approved = state.get("is_approved", False)
    max_iterations = state.get("max_iterations", 3)
    current_iteration = state.get("iteration", 0)
    
    p = state.get("professionalism_score", 0)
    e = state.get("empathy_score", 0)
    g = state.get("grammar_score", 0)
    
    # Construir razonamiento de la decisión
    if is_approved:
        thought = (
            f"Todas las puntuaciones superan el umbral de 7/10: "
            f"Profesionalismo={p}, Empatia={e}, Gramatica={g}. "
            f"El correo cumple con los estandares de calidad."
        )
        decision = "end"
        action = "FINALIZAR - Correo aprobado"
        print(f"✅ Router: {action}")
    elif current_iteration >= max_iterations:
        thought = (
            f"Se alcanzó el limite de {max_iterations} iteraciones. "
            f"Puntuaciones finales: Profesionalismo={p}, Empatia={e}, Gramatica={g}. "
            f"Aunque no todas superan 7/10, se detiene el proceso para evitar loops."
        )
        decision = "end"
        action = f"FINALIZAR - Limite de {max_iterations} iteraciones alcanzado"
        print(f"⏹️  Router: {action}")
    else:
        below = []
        if p < 7:
            below.append(f"Profesionalismo={p}")
        if e < 7:
            below.append(f"Empatia={e}")
        if g < 7:
            below.append(f"Gramatica={g}")
        
        thought = (
            f"El correo NO fue aprobado. Puntuaciones bajo el umbral: {', '.join(below)}. "
            f"Iteración actual: {current_iteration}/{max_iterations}. "
            f"Queda margen para mejorar, enviando al reescritor."
        )
        decision = "rewrite"
        action = f"CONTINUAR - Enviar al reescritor (iteración {current_iteration + 1})"
        print(f"🔄 Router: {action}")
    
    # Nota: should_continue no puede agregar al estado directamente
    # porque es una función de routing, no un nodo.
    # La traza del router se registra en el estado a través de un nodo separado.
    # Guardamos la info en el propio state para que el siguiente nodo pueda accederla.
    # Pero como LangGraph no permite mutar estado en edges, usamos prints.
    print(f"   💭 Router Thought: {thought}")
    
    return decision
