# Email Polisher - Sistema de Agentes con LangGraph

Sistema inteligente que transforma instrucciones informales en correos profesionales, empáticos y sin errores usando Google Gemini y LangGraph.

## Características

- 🤖 **Sistema multi-agente**: Redactor, Revisor y Reescritor trabajan en ciclo iterativo
- 📊 **Evaluación automática**: Puntuación en profesionalismo, empatía y gramática
- 🎨 **Interfaz Streamlit**: Visualización paso a paso del proceso de mejora
- 🔄 **Mejora iterativa**: Hasta 3 iteraciones automáticas para perfeccionar el correo
- 🌐 **Multi-idioma**: Detecta automáticamente el idioma de entrada

## Instalación

1. Clona el repositorio y navega al directorio:
```bash
cd proyecto-agentes
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

3. Configura tu API key de Google:
```bash
cp .env.example .env
# Edita .env y añade tu GOOGLE_API_KEY
```

## Uso

Inicia la aplicación Streamlit:
```bash
streamlit run app.py
```

Luego abre tu navegador en `http://localhost:8501` y escribe instrucciones informales como:
- "Dile a mi jefe que no voy mañana porque estoy enfermo"
- "Avisa al equipo que la reunión se pospone"
- "Pídele a Juan el reporte que me debe"

## Arquitectura

El sistema usa un grafo de LangGraph con 3 nodos principales:

1. **Draft Writer**: Convierte tu instrucción informal en un primer borrador
2. **Reviewer**: Evalúa el borrador y da feedback
3. **Rewriter**: Mejora el borrador según el feedback

El ciclo se repite hasta que el correo alcanza puntuaciones >= 7/10 en todas las dimensiones o se alcanzan 3 iteraciones.

## Configuración

Desde la interfaz web puedes ajustar:
- Modelo de Gemini (múltiples opciones de generación 2.5 y 3)
- Número máximo de iteraciones
- Idioma de salida

### Modelos Disponibles (2026)

**Generación 2.5 (Estables - Recomendados):**
- **gemini-2.5-flash** ✅ (Por defecto): Mejor relación precio-rendimiento, 1M tokens de contexto
- **gemini-2.5-flash-lite**: Ultra rápido y económico, ideal para alto volumen
- **gemini-2.5-pro**: Razonamiento avanzado para problemas complejos

**Generación 3 (Preview - Más Avanzados):**
- **gemini-3-flash-preview**: Balanceado, velocidad y escala con IA de frontera
- **gemini-3-pro-preview**: El más inteligente, state-of-the-art en razonamiento multimodal

## Estructura del proyecto

```
proyecto-agentes/
  ├── app.py                 # Interfaz Streamlit
  ├── test_cli.py           # Script de prueba CLI
  ├── requirements.txt      # Dependencias
  ├── .env                  # Variables de entorno (no incluido en git)
  ├── .env.example          # Plantilla de configuración
  │
  ├── README.md             # Este archivo
  ├── QUICKSTART.md         # Inicio rápido en 5 minutos
  ├── INSTALL.md            # Guía de instalación
  ├── MODELS.md             # Guía de modelos de Gemini 2026
  ├── ARCHITECTURE.md       # Arquitectura técnica
  ├── FAQ.md                # Preguntas frecuentes
  ├── CHANGELOG.md          # Registro de cambios
  ├── examples.txt          # 50+ ejemplos de uso
  │
  └── src/                  # Código fuente
      ├── __init__.py       # Módulo Python
      ├── state.py          # Definición del estado del grafo
      ├── nodes.py          # Funciones de los nodos del grafo
      ├── graph.py          # Construcción del grafo LangGraph
      └── prompts.py        # Templates de prompts
```

## Obtener una API Key de Google

1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Crea un nuevo proyecto o selecciona uno existente
3. Genera una API key
4. Copia la key a tu archivo `.env`

## Licencia

MIT