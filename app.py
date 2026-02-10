"""
Interfaz Streamlit para el Email Polisher.
Incluye visualización de traza ReAct + Chain of Thought.
"""
import os
import streamlit as st
from dotenv import load_dotenv

from src.graph import create_email_polisher_graph
from src.state import EmailState

# Cargar variables de entorno
load_dotenv()

# Configuración de la página
st.set_page_config(
    page_title="Email Polisher",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .final-email {
        padding: 2rem;
        border-radius: 10px;
        background-color: #e8f5e9;
        border: 2px solid #4caf50;
        font-family: 'Courier New', monospace;
        white-space: pre-wrap;
    }
    .thought-box {
        padding: 1rem 1.2rem;
        border-radius: 8px;
        background-color: #fff3e0;
        border-left: 4px solid #ff9800;
        margin: 0.5rem 0;
        font-size: 0.9rem;
        line-height: 1.5;
    }
    .action-box {
        padding: 0.8rem 1.2rem;
        border-radius: 8px;
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
        margin: 0.5rem 0;
        font-size: 0.9rem;
    }
    .observation-box {
        padding: 0.8rem 1.2rem;
        border-radius: 8px;
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
        margin: 0.5rem 0;
        font-size: 0.9rem;
    }
    .agent-header {
        font-size: 1.1rem;
        font-weight: bold;
        margin-bottom: 0.3rem;
    }
    .trace-step {
        padding: 1rem;
        border-radius: 10px;
        background-color: #fafafa;
        border: 1px solid #e0e0e0;
        margin: 0.8rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Mapeo de nombres de agentes a iconos y etiquetas
AGENT_CONFIG = {
    "draft_writer": {"icon": "📝", "label": "Redactor", "color": "#4caf50"},
    "reviewer": {"icon": "🔍", "label": "Revisor", "color": "#ff9800"},
    "rewriter": {"icon": "✏️", "label": "Reescritor", "color": "#2196f3"},
    "router": {"icon": "🔀", "label": "Router", "color": "#9c27b0"},
}


def initialize_session_state():
    """Inicializa el estado de la sesión de Streamlit."""
    if "result" not in st.session_state:
        st.session_state.result = None
    if "running" not in st.session_state:
        st.session_state.running = False


def display_score(label: str, score: int, max_score: int = 10):
    """Muestra una puntuación con barra de progreso."""
    percentage = (score / max_score) * 100
    color = "#4caf50" if score >= 7 else "#ff9800" if score >= 5 else "#f44336"
    
    st.markdown(f"**{label}**")
    st.progress(percentage / 100)
    st.markdown(
        f"<span style='color: {color}; font-weight: bold; font-size: 1.2rem;'>"
        f"{score}/{max_score}</span>",
        unsafe_allow_html=True
    )


def render_trace_step(step: dict, index: int):
    """Renderiza un paso individual de la traza ReAct."""
    agent = step.get("agent", "unknown")
    config = AGENT_CONFIG.get(agent, {"icon": "?", "label": agent, "color": "#666"})
    iteration = step.get("iteration", "?")
    
    st.markdown(
        f"<div class='agent-header'>"
        f"Paso {index} &mdash; {config['icon']} {config['label']} "
        f"<span style='color: #999; font-size: 0.85rem;'>(Iteracion {iteration})</span>"
        f"</div>",
        unsafe_allow_html=True
    )
    
    # THOUGHT (CoT)
    thought = step.get("thought", "")
    if thought:
        st.markdown(
            f"<div class='thought-box'>"
            f"<strong>💭 Thought (Chain of Thought):</strong><br/>{thought}"
            f"</div>",
            unsafe_allow_html=True
        )
    
    # ACTION
    action = step.get("action", "")
    if action:
        st.markdown(
            f"<div class='action-box'>"
            f"<strong>🎬 Action:</strong><br/>{action}"
            f"</div>",
            unsafe_allow_html=True
        )
    
    # OBSERVATION
    observation = step.get("observation", "")
    if observation:
        st.markdown(
            f"<div class='observation-box'>"
            f"<strong>👁️ Observation:</strong><br/>{observation}"
            f"</div>",
            unsafe_allow_html=True
        )


def render_full_trace(trace: list[dict]):
    """Renderiza la traza ReAct completa."""
    if not trace:
        st.info("No hay traza disponible.")
        return
    
    for i, step in enumerate(trace, 1):
        render_trace_step(step, i)
        if i < len(trace):
            st.markdown(
                "<div style='text-align: center; color: #bbb; font-size: 1.5rem;'>⬇️</div>",
                unsafe_allow_html=True
            )


def main():
    """Función principal de la aplicación."""
    initialize_session_state()
    
    # Header
    st.markdown("<div class='main-header'>✨ Email Polisher</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='subtitle'>Transforma instrucciones informales en correos profesionales "
        "&mdash; con traza ReAct + Chain of Thought</div>",
        unsafe_allow_html=True
    )
    
    # Verificar API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        st.error(
            "No se encontro GOOGLE_API_KEY en las variables de entorno. "
            "Por favor, crea un archivo .env con tu API key."
        )
        st.code("GOOGLE_API_KEY=tu_api_key_aqui")
        st.stop()
    
    # =========================================================================
    # Sidebar - Configuración
    # =========================================================================
    with st.sidebar:
        st.header("Configuracion")
        
        st.subheader("Modelo")
        model_option = st.selectbox(
            "Modelo de Gemini",
            [
                "gemini-2.5-flash",
                "gemini-2.5-flash-lite",
                "gemini-2.5-pro",
                "gemini-3-flash-preview",
                "gemini-3-pro-preview"
            ],
            help="2.5 Flash es el más equilibrado. Pro y 3.x son más capaces"
        )
        
        st.subheader("Iteraciones")
        max_iterations = st.slider(
            "Maximo de iteraciones",
            min_value=1,
            max_value=5,
            value=3,
            help="Numero maximo de ciclos de mejora"
        )
        
        st.divider()
        
        st.subheader("Ejemplo de uso")
        st.markdown("""
        Escribe instrucciones informales como:
        
        - "Dile a mi jefe que no voy manana porque estoy enfermo"
        - "Avisa al equipo que la reunion se pospone"
        - "Pidele a Juan el reporte que me debe"
        """)
        
        st.divider()
        
        st.subheader("Flujo ReAct")
        st.markdown("""
        Cada agente sigue el patron **ReAct**:
        
        1. 💭 **Thought**: Razonamiento Chain of Thought
        2. 🎬 **Action**: Accion a ejecutar
        3. 👁️ **Observation**: Resultado observado
        4. 🔄 Repite hasta aprobar
        """)
    
    # =========================================================================
    # Main area - Input
    # =========================================================================
    st.subheader("Tu instruccion")
    user_input = st.text_area(
        "Escribe aqui tu mensaje informal",
        placeholder="Ejemplo: Dile a mi jefe que no voy manana porque estoy enfermo",
        height=100,
        key="user_input"
    )
    
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        polish_button = st.button(
            "✨ Pulir correo",
            type="primary",
            use_container_width=True
        )
    
    # =========================================================================
    # Procesamiento
    # =========================================================================
    if polish_button and user_input.strip():
        st.session_state.running = True
        st.session_state.result = None
        
        with st.spinner("Los agentes estan razonando y trabajando..."):
            try:
                app = create_email_polisher_graph()
                
                initial_state: EmailState = {
                    "original_request": user_input,
                    "current_draft": "",
                    "review_feedback": "",
                    "professionalism_score": 0,
                    "empathy_score": 0,
                    "grammar_score": 0,
                    "is_approved": False,
                    "iteration": 0,
                    "max_iterations": max_iterations,
                    "model_name": model_option,
                    "history": [],
                    "trace": [],
                }
                
                final_state = app.invoke(initial_state)
                st.session_state.result = final_state
                st.session_state.running = False
                
            except Exception as e:
                st.error(f"Error al procesar: {str(e)}")
                st.session_state.running = False
                return
    
    # =========================================================================
    # Resultados
    # =========================================================================
    if st.session_state.result:
        result = st.session_state.result
        
        st.divider()
        
        # ----- Puntuaciones finales -----
        st.subheader("Puntuaciones Finales")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            display_score("Profesionalismo", result["professionalism_score"])
        with col2:
            display_score("Empatia", result["empathy_score"])
        with col3:
            display_score("Gramatica", result["grammar_score"])
        
        st.divider()
        
        # ----- Traza ReAct + CoT -----
        trace = result.get("trace", [])
        if trace:
            st.subheader("Traza ReAct + Chain of Thought")
            
            # Tabs para vista compacta vs completa
            tab_compacta, tab_completa = st.tabs(["Vista Compacta", "Vista Completa"])
            
            with tab_compacta:
                for i, step in enumerate(trace, 1):
                    agent = step.get("agent", "unknown")
                    config = AGENT_CONFIG.get(agent, {"icon": "?", "label": agent})
                    iteration = step.get("iteration", "?")
                    thought_preview = step.get("thought", "")[:150]
                    if len(step.get("thought", "")) > 150:
                        thought_preview += "..."
                    
                    with st.expander(
                        f"Paso {i}: {config['icon']} {config['label']} "
                        f"(Iter. {iteration}) — {step.get('action', '')[:60]}"
                    ):
                        render_trace_step(step, i)
            
            with tab_completa:
                render_full_trace(trace)
            
            st.divider()
        
        # ----- Historial de borradores -----
        if len(result.get("history", [])) > 1:
            with st.expander(
                f"Ver historial de borradores ({len(result['history'])} versiones)",
                expanded=False
            ):
                for i, draft in enumerate(result["history"], 1):
                    st.markdown(f"**Version {i}:**")
                    st.code(draft, language=None)
                    if i < len(result["history"]):
                        st.divider()
        
        # ----- Correo final -----
        st.subheader("Correo Final")
        
        if result["is_approved"]:
            st.success("Correo aprobado - Todas las puntuaciones son >= 7")
        else:
            st.warning(
                f"Se alcanzo el limite de {result.get('max_iterations', max_iterations)} iteraciones"
            )
        
        st.markdown(
            f"<div class='final-email'>{result['current_draft']}</div>",
            unsafe_allow_html=True
        )
        
        # Feedback final
        if result.get("review_feedback"):
            with st.expander("Feedback del revisor", expanded=False):
                st.info(result["review_feedback"])


if __name__ == "__main__":
    main()
