# Preguntas Frecuentes (FAQ)

## Instalación y Configuración

### ¿Cómo obtengo una API key de Google?

1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Inicia sesión con tu cuenta de Google
3. Haz clic en "Create API Key" o "Get API Key"
4. Copia la key generada
5. Pégala en tu archivo `.env`

### ¿La API de Google Gemini es gratuita?

Sí, Google ofrece un tier gratuito generoso para Gemini:
- 15 solicitudes por minuto
- 1 millón de tokens por minuto
- 1,500 solicitudes por día

Para uso personal y desarrollo, esto es más que suficiente.

### ¿Necesito una tarjeta de crédito?

No, el tier gratuito de Gemini no requiere tarjeta de crédito.

### Error: "ModuleNotFoundError: No module named 'langgraph'"

Esto significa que las dependencias no están instaladas. Ejecuta:

```bash
pip install -r requirements.txt
```

Si el error persiste, verifica que el entorno virtual esté activado.

### Error: "No se encontró GOOGLE_API_KEY"

Verifica:
1. Que el archivo `.env` existe en la raíz del proyecto
2. Que dentro del archivo está la línea: `GOOGLE_API_KEY=tu_key_aqui`
3. Que no hay espacios alrededor del `=`
4. Que la API key está completa (sin cortar)

## Uso del Sistema

### ¿En qué idiomas funciona?

El sistema funciona en cualquier idioma, pero está optimizado para español e inglés. Detecta automáticamente el idioma de tu instrucción y genera el correo en ese idioma.

### ¿Cuánto tarda en procesar un correo?

Típicamente:
- 1 iteración: 5-10 segundos
- 2 iteraciones: 10-20 segundos  
- 3 iteraciones: 15-30 segundos

El tiempo depende de la latencia de la API de Google.

### ¿Por qué se detuvo en 3 iteraciones sin aprobar?

El sistema tiene un límite de iteraciones (default: 3) para:
- Evitar loops infinitos
- Controlar costos de API
- Garantizar tiempo de respuesta razonable

Aunque no alcance el umbral de aprobación (7/10 en todas las métricas), el correo en la iteración 3 generalmente es de alta calidad.

### ¿Puedo cambiar el número de iteraciones?

Sí, en la barra lateral de Streamlit puedes ajustar el "Máximo de iteraciones" entre 1 y 5.

### Las puntuaciones son bajas pero el correo se ve bien

Los LLMs pueden ser autocríticos. Una puntuación de 6/10 no significa que el correo sea malo. Considera:
- El contexto original (instrucción muy informal puede resultar en score más bajo)
- La expectativa del modelo (standards muy altos)
- El contenido real del correo (lo importante es que sea usable)

## Problemas Técnicos

### Error: "API quota exceeded"

Has alcanzado el límite de solicitudes. Espera un poco o verifica:
- Límite de 15 RPM (solicitudes por minuto)
- Límite de 1,500 solicitudes por día

Si necesitas más, considera el tier de pago de Google.

### El correo tiene errores gramaticales obvios

Esto puede pasar si:
1. El revisor es demasiado permisivo en una iteración
2. La API tuvo un fallo momentáneo
3. La instrucción original era muy ambigua

**Solución**: Vuelve a ejecutar con la misma instrucción o reformúlala.

### Error: "Couldn't parse JSON response"

El modelo a veces devuelve texto en vez de JSON puro. El sistema tiene fallbacks:
- Intenta extraer JSON de bloques markdown
- Si falla, usa scores default de 5/10
- El proceso continúa (no se detiene)

Si ocurre frecuentemente, puede ser un problema temporal de la API.

### La interfaz de Streamlit no carga

Verifica:
1. Que ejecutaste: `streamlit run app.py`
2. Que el puerto 8501 no está bloqueado por firewall
3. Que Python puede ejecutar el script sin errores

Mira los logs en la terminal para detalles.

### Error: "Rate limit error" o "429 Too Many Requests"

Estás haciendo demasiadas solicitudes muy rápido. Espera 1-2 minutos e intenta de nuevo.

## Personalización

### ¿Puedo cambiar los prompts?

Sí, edita `src/prompts.py` para ajustar:
- Nivel de formalidad
- Estructura del correo
- Criterios de evaluación
- Tono y estilo

### ¿Puedo agregar nuevos modelos de Gemini?

Sí, los modelos disponibles en 2026 son:

**Generación 2.5 (Estables):**
- `gemini-2.5-flash`: Mejor relación precio-rendimiento (default recomendado) ✅
- `gemini-2.5-flash-lite`: Ultra rápido y económico
- `gemini-2.5-pro`: Razonamiento avanzado

**Generación 3 (Preview):**
- `gemini-3-flash-preview`: Balanceado con IA de frontera
- `gemini-3-pro-preview`: El más inteligente disponible

Puedes seleccionarlos desde la barra lateral de Streamlit, o agregar nuevos modelos editando:
1. Las opciones en `app.py` (línea del selectbox)
2. El modelo por defecto en `src/nodes.py` si lo deseas

### ¿Puedo agregar más métricas de evaluación?

Sí, necesitas:
1. Agregar campo a `EmailState` en `src/state.py`
2. Actualizar `ReviewResult` en `src/nodes.py`
3. Modificar `REVIEWER_PROMPT` en `src/prompts.py`
4. Actualizar la UI en `app.py` para mostrar la métrica

### ¿Puedo cambiar el umbral de aprobación?

Sí, en `src/prompts.py`, dentro de `REVIEWER_PROMPT`, cambia:

```json
"is_approved": <true si TODAS las puntuaciones son >= 7, false en caso contrario>
```

Por ejemplo, para un umbral de 8:

```json
"is_approved": <true si TODAS las puntuaciones son >= 8, false en caso contrario>
```

## Mejores Prácticas

### ¿Cómo escribir mejores instrucciones?

**Buenas instrucciones**:
- "Dile a mi jefe que no voy mañana porque estoy enfermo"
- "Avisa al equipo que la reunión se pospone al viernes"
- "Pídele a María el reporte de ventas del mes pasado"

**Instrucciones ambiguas**:
- "Escribe un correo" (sin contexto)
- "Jefe enfermo" (muy corta)
- "Dile algo" (sin especificidad)

**Tips**:
- Menciona el destinatario (jefe, equipo, cliente, colega)
- Incluye el motivo o contexto
- Sé específico pero conciso

### ¿Cuándo usar cada modelo de Gemini?

**Usa 2.5 Flash (default)** cuando:
- Necesitas el mejor balance precio-rendimiento ✅
- Los correos son estándar o moderadamente complejos
- Quieres velocidad y calidad

**Usa 2.5 Flash-Lite** cuando:
- Necesitas máxima velocidad y bajo costo
- Alto volumen de procesamiento
- Los correos son simples

**Usa 2.5 Pro** cuando:
- Los correos son muy complejos o técnicos
- Necesitas razonamiento avanzado
- El contexto requiere análisis profundo

**Usa 3.x Preview** cuando:
- Quieres probar las capacidades más avanzadas
- Necesitas el estado del arte en IA
- Estás dispuesto a usar modelos en preview

### ¿Debo revisar el correo generado antes de enviarlo?

**Siempre revisa el correo generado**. Aunque el sistema es bueno, puede:
- Inventar detalles no mencionados
- Malinterpretar intenciones sutiles
- Tener errores ocasionales

Trata el resultado como un borrador de alta calidad que necesita tu revisión final.

## Desarrollo y Contribución

### ¿Puedo usar esto en mi proyecto comercial?

Sí, el proyecto usa licencia MIT que permite uso comercial. Sin embargo:
- Respeta los términos de servicio de Google Gemini API
- Considera cambiar al tier de pago para uso comercial
- Da crédito si lo deseas (no obligatorio)

### ¿Cómo puedo contribuir?

Algunas ideas:
1. Reporta bugs o problemas
2. Sugiere mejoras a los prompts
3. Agrega soporte para más LLMs (OpenAI, Anthropic, etc.)
4. Mejora la UI de Streamlit
5. Agrega tests unitarios
6. Mejora la documentación

### ¿Puedo usar otro LLM en vez de Gemini?

Sí, LangChain soporta múltiples proveedores. Para usar OpenAI por ejemplo:

1. Instala: `pip install langchain-openai`
2. En `src/nodes.py`, reemplaza:
   ```python
   from langchain_openai import ChatOpenAI
   def create_llm(...):
       return ChatOpenAI(model="gpt-4o", ...)
   ```
3. Cambia la variable de entorno a `OPENAI_API_KEY`

### ¿El sistema guarda mis correos?

No, el sistema no guarda ningún correo en disco ni envía datos a ningún servicio excepto la API de Google Gemini para procesamiento. Cada ejecución es independiente y los datos solo existen en memoria durante la ejecución.

## Solución de Problemas Avanzados

### Los correos suenan muy formales

Ajusta `src/prompts.py` en `DRAFT_WRITER_PROMPT` para reducir formalidad:

```python
"Mantén un tono profesional pero más casual y cercano"
```

### Los correos son muy largos

En el prompt del redactor, agrega:

```python
"El correo debe ser conciso, máximo 3 párrafos cortos"
```

### El sistema no respeta mi intención

Si esto ocurre frecuentemente:
1. Sé más explícito en tu instrucción
2. Ajusta el prompt del redactor para enfatizar fidelidad al original
3. Considera usar Gemini Pro en vez de Flash

### Quiero logs más detallados

En `src/nodes.py`, agrega más prints o usa logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.debug(f"Borrador generado: {draft[:100]}...")
```

## Recursos Adicionales

- [Documentación de LangGraph](https://langchain-ai.github.io/langgraph/)
- [Google AI Studio](https://makersuite.google.com/)
- [Streamlit Gallery](https://streamlit.io/gallery)
- [Archivo ARCHITECTURE.md](ARCHITECTURE.md) - Detalles técnicos
- [Archivo INSTALL.md](INSTALL.md) - Guía de instalación paso a paso

## Contacto y Soporte

Si tienes preguntas no cubiertas aquí:
1. Revisa los logs en la terminal
2. Lee ARCHITECTURE.md para entender el flujo
3. Revisa el código en `src/` (está bien comentado)
4. Consulta la documentación oficial de las librerías usadas
