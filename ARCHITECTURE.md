# Arquitectura del Email Polisher

Este documento describe la arquitectura técnica del sistema Email Polisher construido con LangGraph.

## Visión General

El Email Polisher es un sistema multi-agente que mejora iterativamente correos electrónicos hasta alcanzar estándares de calidad profesional.

## Diagrama de Flujo del Grafo

```mermaid
graph TD
    Start([Usuario ingresa instrucción]) --> Init[Inicializar EmailState]
    Init --> DraftWriter[Draft Writer Node]
    DraftWriter -->|Genera borrador inicial| Reviewer[Reviewer Node]
    Reviewer -->|Evalúa y puntúa| Decision{¿Aprobado?}
    Decision -->|Sí: todas >= 7| End([Email Final])
    Decision -->|No y < max iter| Rewriter[Rewriter Node]
    Decision -->|No y >= max iter| End
    Rewriter -->|Mejora borrador| Reviewer
    
    style Start fill:#e1f5e1
    style End fill:#e1f5e1
    style DraftWriter fill:#bbdefb
    style Reviewer fill:#fff9c4
    style Rewriter fill:#f8bbd0
    style Decision fill:#ffe0b2
```

## Componentes del Sistema

### 1. Estado (EmailState)

El estado es el núcleo del grafo y contiene toda la información compartida entre nodos.

**Ubicación**: `src/state.py`

**Campos**:
- `original_request`: Instrucción informal del usuario
- `current_draft`: Versión actual del correo
- `review_feedback`: Comentarios del revisor
- `professionalism_score`: Puntuación 1-10
- `empathy_score`: Puntuación 1-10  
- `grammar_score`: Puntuación 1-10
- `is_approved`: Boolean de aprobación
- `iteration`: Contador de iteraciones
- `max_iterations`: Límite de iteraciones
- `history`: Lista de todos los borradores

### 2. Nodos del Grafo

**Ubicación**: `src/nodes.py`

#### Draft Writer (Redactor)
- **Entrada**: `original_request`
- **Proceso**: Convierte instrucción informal en correo profesional estructurado
- **Salida**: `current_draft`, incrementa `iteration`
- **LLM**: Gemini con temperatura 0.7 (creatividad moderada)

#### Reviewer (Revisor)
- **Entrada**: `current_draft`, `original_request`
- **Proceso**: Evalúa en 3 dimensiones y genera feedback JSON estructurado
- **Salida**: Scores, `feedback`, `is_approved`
- **LLM**: Gemini con temperatura 0.3 (evaluación consistente)
- **Validación**: Usa Pydantic para parsear y validar JSON

#### Rewriter (Reescritor)
- **Entrada**: `current_draft`, `review_feedback`, scores
- **Proceso**: Mejora el borrador basado en feedback específico
- **Salida**: Nuevo `current_draft` mejorado
- **LLM**: Gemini con temperatura 0.7

### 3. Lógica de Decisión

**Función**: `should_continue(state) -> str`

**Criterios de finalización**:
1. `is_approved == True` → termina con éxito
2. `iteration >= max_iterations` → termina por límite
3. Caso contrario → continua a rewriter

**Retorna**:
- `"end"`: Terminar el grafo
- `"rewrite"`: Continuar a rewriter

### 4. Prompts

**Ubicación**: `src/prompts.py`

Tres templates principales optimizados para Gemini:

1. **DRAFT_WRITER_PROMPT**: Guía estructura (Asunto, Saludo, Cuerpo, Despedida)
2. **REVIEWER_PROMPT**: Solicita JSON con scores y feedback
3. **REWRITER_PROMPT**: Proporciona contexto completo para mejora dirigida

### 5. Construcción del Grafo

**Ubicación**: `src/graph.py`

```python
workflow = StateGraph(EmailState)
workflow.add_node("draft_writer", draft_writer)
workflow.add_node("reviewer", reviewer)
workflow.add_node("rewriter", rewriter)

workflow.set_entry_point("draft_writer")
workflow.add_edge("draft_writer", "reviewer")
workflow.add_conditional_edges("reviewer", should_continue, {...})
workflow.add_edge("rewriter", "reviewer")

app = workflow.compile()
```

## Flujo de Datos

### Iteración 1 (Borrador Inicial)
```
Usuario → draft_writer → EmailState.current_draft
        ↓
    reviewer → EmailState.scores + feedback
        ↓
    Decisión
```

### Iteraciones 2-N (Mejora)
```
EmailState.current_draft + feedback → rewriter
        ↓
    EmailState.current_draft (mejorado)
        ↓
    reviewer → EmailState.scores + feedback
        ↓
    Decisión
```

## Interfaz de Usuario

**Ubicación**: `app.py`

### Componentes de Streamlit

1. **Sidebar**: Configuración (modelo, max_iterations)
2. **Input Area**: Texto informal del usuario
3. **Progress**: Spinner durante ejecución
4. **Results Panel**:
   - Métricas finales con progress bars
   - Historial de iteraciones (expandible)
   - Correo final con estilo
   - Feedback del revisor

### Flujo de Interacción

```mermaid
sequenceDiagram
    participant U as Usuario
    participant UI as Streamlit UI
    participant G as LangGraph
    participant LLM as Gemini API
    
    U->>UI: Ingresa instrucción
    U->>UI: Click "Pulir correo"
    UI->>G: invoke(initial_state)
    
    loop Hasta aprobación o max iter
        G->>LLM: draft_writer/rewriter prompt
        LLM->>G: Borrador
        G->>LLM: reviewer prompt
        LLM->>G: JSON con scores
        G->>G: should_continue()
    end
    
    G->>UI: final_state
    UI->>U: Muestra correo pulido
```

## Manejo de Errores

### Parseo de JSON del Reviewer

Si el LLM devuelve JSON inválido:
1. Intenta extraer de bloques markdown ```json```
2. Si falla, usa fallback con scores 5/10
3. Continúa ejecución (no falla completamente)

### API Errors

- Verificación de API key al inicio
- Manejo de excepciones en nodos
- Mensajes de error claros en UI

## Optimizaciones

### Temperatura del LLM

- **Redactor/Reescritor**: 0.7 (creatividad moderada)
- **Revisor**: 0.3 (consistencia en evaluación)

### Estructura del Estado

- `history`: Usa `Annotated[list, add]` para agregación automática
- Otros campos: Se reemplazan (no se agregan)

### Límite de Iteraciones

- Default: 3 iteraciones
- Configurable desde UI
- Previene loops infinitos
- Balance entre calidad y costo

## Extensibilidad

### Agregar Nuevos Nodos

```python
def nuevo_nodo(state: EmailState) -> dict:
    # Lógica del nodo
    return {"campo": valor}

workflow.add_node("nuevo_nodo", nuevo_nodo)
workflow.add_edge("nodo_anterior", "nuevo_nodo")
```

### Agregar Nuevas Métricas

1. Añadir campo a `EmailState`
2. Actualizar `ReviewResult` en nodes.py
3. Modificar `REVIEWER_PROMPT` para incluir nueva métrica
4. Actualizar UI para mostrar nueva métrica

### Cambiar Criterios de Aprobación

Modificar `ReviewResult.is_approved` en el prompt del revisor o la lógica en `should_continue()`.

## Tecnologías Clave

- **LangGraph 0.2.45**: Orquestación de grafos de agentes
- **LangChain Core 0.3.21**: Abstracciones de LLM
- **LangChain Google GenAI 2.0.5**: Integración con Gemini
- **Pydantic 2.10.3**: Validación de esquemas
- **Streamlit 1.40.2**: Framework de UI web
- **Python-dotenv 1.0.1**: Gestión de variables de entorno

## Consideraciones de Producción

### Seguridad
- API keys en variables de entorno
- No se almacenan correos en disco
- `.gitignore` protege `.env`

### Costos
- Usa Gemini Flash por defecto (económico)
- Límite de iteraciones controla costos
- ~3-5 llamadas API por ejecución típica

### Escalabilidad
- Stateless: cada ejecución es independiente
- Paralelizable: múltiples usuarios simultáneos
- Sin base de datos (opcionalmente agregar logging)

## Debugging

### Logs en Consola

Cada nodo imprime su estado:
```
📝 Redactor: Generando borrador inicial...
🔍 Revisor: Evaluando borrador (iteración 1)...
   📊 Profesionalismo: 8/10
   💝 Empatía: 7/10
   ✍️  Gramática: 9/10
   ✅ Aprobado: Sí
```

### Script CLI de Prueba

`test_cli.py` permite probar sin UI para debugging rápido.

### Visualización del Grafo

LangGraph puede exportar visualización del grafo:
```python
from IPython.display import Image
Image(app.get_graph().draw_png())
```

## Referencias

- [Documentación de LangGraph](https://langchain-ai.github.io/langgraph/)
- [Google AI Python SDK](https://ai.google.dev/tutorials/python_quickstart)
- [Streamlit Docs](https://docs.streamlit.io/)
