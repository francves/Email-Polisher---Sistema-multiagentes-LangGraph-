# Changelog - Email Polisher

## [1.1.0] - 2026-02-06

### Actualizado
- **Modelos de Gemini actualizados a 2026**: Cambiados a los modelos oficiales más recientes
- **Modelo por defecto**: Ahora usa `gemini-2.5-flash` (estable, 1M tokens de contexto)
- **Nuevas opciones de modelo**:
  - `gemini-2.5-flash` (por defecto) - Mejor relación precio-rendimiento
  - `gemini-2.5-flash-lite` - Ultra rápido y económico
  - `gemini-2.5-pro` - Razonamiento avanzado
  - `gemini-3-flash-preview` - Generación 3 balanceado
  - `gemini-3-pro-preview` - El más inteligente disponible

### Mejorado
- Selector de modelos en UI con todas las opciones actuales de 2026
- Documentación actualizada con información de modelos actuales
- Mayor contexto disponible (1,048,576 tokens de input)

## [1.0.1] - 2026-02-06

### Corregido
- **Modelo no disponible**: Cambiado de `gemini-2.0-flash-exp` (no disponible) a `gemini-1.5-flash` (disponible y estable)
- **Configuración de modelo**: Ahora el modelo seleccionado en la UI se aplica correctamente a todos los nodos
- **Opciones del selector**: Actualizadas a modelos que existen en la API de Google:
  - `gemini-1.5-flash` (recomendado por defecto)
  - `gemini-1.5-pro` (más capaz)
  - `gemini-pro` (versión estable anterior)

### Mejorado
- Añadido campo `model_name` al `EmailState` para pasar el modelo seleccionado a través del grafo
- Los tres nodos (draft_writer, reviewer, rewriter) ahora respetan el modelo configurado
- Actualizada documentación para reflejar los modelos disponibles reales

### Técnico
- `src/state.py`: Agregado campo `model_name: str`
- `src/nodes.py`: Todos los nodos ahora leen `model_name` del estado
- `src/graph.py`: Función `run_email_polisher` acepta parámetro `model_name`
- `app.py`: Selector actualizado con modelos correctos y el valor se pasa al estado inicial
- `test_cli.py`: Actualizado para usar modelo correcto

## [1.0.0] - 2026-02-06

### Añadido
- Implementación inicial del Email Polisher con LangGraph
- Sistema multi-agente con 3 nodos: Redactor, Revisor y Reescritor
- Evaluación en 3 dimensiones: profesionalismo, empatía y gramática
- Interfaz web con Streamlit
- Visualización paso a paso de iteraciones
- Historial de borradores
- Configuración de máximo de iteraciones
- Documentación completa:
  - README.md
  - QUICKSTART.md
  - INSTALL.md
  - ARCHITECTURE.md
  - FAQ.md
  - examples.txt
- Script de prueba CLI (test_cli.py)
- Licencia MIT

### Modelos Soportados
- Google Gemini vía LangChain
- Configuración flexible de temperatura por nodo
- Integración con `langchain-google-genai`

### Características
- Mejora iterativa automática hasta 3 veces (configurable)
- Umbral de aprobación: puntuaciones >= 7/10 en todas las dimensiones
- Detección automática de idioma
- Prompts optimizados en español
- Manejo robusto de errores en parseo de JSON
- UI moderna con métricas visuales y progress bars
