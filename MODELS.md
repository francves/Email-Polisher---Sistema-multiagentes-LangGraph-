# Modelos de Gemini Disponibles en 2026

Este documento detalla todos los modelos de Google Gemini disponibles para el Email Polisher en 2026.

## Modelos Recomendados para Email Polisher

### 🌟 gemini-2.5-flash (Por Defecto)
- **Estado**: Estable
- **Actualización**: Junio 2025
- **Límites**: 1,048,576 tokens input / 65,536 tokens output
- **Por qué es recomendado**: 
  - Mejor relación precio-rendimiento
  - Velocidad óptima para correos
  - Contexto amplio de 1M tokens
  - Soporte completo de function calling
  - Estable y confiable

### ⚡ gemini-2.5-flash-lite
- **Estado**: Estable
- **Actualización**: Julio 2025
- **Límites**: 1,048,576 tokens input / 65,536 tokens output
- **Cuándo usarlo**:
  - Alto volumen de correos
  - Necesitas máxima velocidad
  - Presupuesto muy ajustado
  - Correos simples y directos

### 🧠 gemini-2.5-pro
- **Estado**: Estable
- **Actualización**: Junio 2025
- **Límites**: 1,048,576 tokens input / 65,536 tokens output
- **Cuándo usarlo**:
  - Correos muy complejos o técnicos
  - Requieres razonamiento profundo
  - Análisis de documentos largos
  - Contexto que requiere pensamiento avanzado

## Modelos de Próxima Generación (Preview)

### 🚀 gemini-3-flash-preview
- **Estado**: Preview
- **Actualización**: Diciembre 2025
- **Límites**: 1,048,576 tokens input / 65,536 tokens output
- **Características**:
  - Balanceado para velocidad y escala
  - IA de frontera
  - Capacidades multimodales avanzadas
- **Nota**: En preview, puede cambiar

### 🎯 gemini-3-pro-preview
- **Estado**: Preview
- **Actualización**: Noviembre 2025
- **Límites**: 1,048,576 tokens input / 65,536 tokens output
- **Características**:
  - El modelo más inteligente disponible
  - State-of-the-art en razonamiento
  - Mejor comprensión multimodal
  - Capacidades agénticas avanzadas
- **Nota**: En preview, puede cambiar

## Comparación Rápida

| Modelo | Velocidad | Costo | Inteligencia | Estado | Recomendado Para |
|--------|-----------|-------|--------------|--------|------------------|
| **2.5-flash** | ⭐⭐⭐⭐ | 💰💰 | ⭐⭐⭐⭐ | Estable | **Uso general** ✅ |
| **2.5-flash-lite** | ⭐⭐⭐⭐⭐ | 💰 | ⭐⭐⭐ | Estable | Alto volumen |
| **2.5-pro** | ⭐⭐⭐ | 💰💰💰 | ⭐⭐⭐⭐⭐ | Estable | Casos complejos |
| **3-flash-preview** | ⭐⭐⭐⭐ | 💰💰 | ⭐⭐⭐⭐⭐ | Preview | Testing gen 3 |
| **3-pro-preview** | ⭐⭐⭐ | 💰💰💰💰 | ⭐⭐⭐⭐⭐ | Preview | Máxima calidad |

## Capacidades Comunes

Todos los modelos listados soportan:
- ✅ Function calling (para el grafo de agentes)
- ✅ Structured outputs (JSON del revisor)
- ✅ Contexto largo (1M tokens)
- ✅ Multi-idioma
- ✅ Caching (para optimización)
- ✅ Batch API (procesamiento masivo)

## Modelos NO Recomendados para Email Polisher

### gemini-2.0-flash
- **Por qué no**: Generación anterior, 2.5-flash es superior
- **Límites reducidos**: Solo 8,192 tokens output

### gemini-2.0-flash-lite  
- **Por qué no**: Generación anterior, 2.5-flash-lite es mejor

### Modelos especializados
- `gemini-2.5-flash-image`: Solo para generación de imágenes
- `gemini-2.5-flash-native-audio-preview-*`: Para audio en tiempo real
- `gemini-*-tts`: Solo para text-to-speech

## Cómo Cambiar el Modelo

### Desde la Interfaz Web (Streamlit)
1. Inicia la app: `streamlit run app.py`
2. En la barra lateral, selecciona "Modelo de Gemini"
3. Elige el modelo deseado
4. El cambio se aplica inmediatamente al procesar correos

### Desde el Código

**En `app.py`** (línea ~103):
```python
model_option = st.selectbox(
    "Modelo de Gemini",
    [
        "gemini-2.5-flash",           # Agregar o quitar modelos aquí
        "gemini-2.5-flash-lite", 
        "gemini-2.5-pro",
        # ...
    ]
)
```

**En `src/nodes.py`** (cambiar default):
```python
def create_llm(model_name: str = "gemini-2.5-flash", ...):
    # Cambiar el valor por defecto aquí
```

**En `test_cli.py`**:
```python
result = run_email_polisher(texto, model_name="gemini-2.5-pro")
```

## Precios Estimados (2026)

**Nota**: Los precios son aproximados y pueden variar. Consulta la [documentación oficial de precios](https://ai.google.dev/pricing).

- **2.5-flash**: ~$0.10 / 1M tokens input, ~$0.30 / 1M tokens output
- **2.5-flash-lite**: ~$0.05 / 1M tokens input, ~$0.15 / 1M tokens output  
- **2.5-pro**: ~$1.25 / 1M tokens input, ~$5.00 / 1M tokens output
- **3.x models**: Precios similares o superiores a 2.5-pro

**Estimación para Email Polisher**:
- Correo típico: ~500 tokens input + ~300 tokens output
- 3 iteraciones: ~1,500 tokens input + ~900 tokens output
- Costo por correo con 2.5-flash: ~$0.0004 (menos de medio centavo)

## Tier Gratuito

Google ofrece un tier gratuito generoso:
- **15 solicitudes por minuto**
- **1 millón de tokens por minuto**
- **1,500 solicitudes por día**

Suficiente para desarrollo y uso personal moderado.

## Migración de Versiones Anteriores

Si actualizaste desde una versión anterior del proyecto:

### De gemini-1.5-x a gemini-2.5-flash
- ✅ Compatible automáticamente
- 🚀 Mejora de rendimiento
- 💰 Costos similares o menores
- 📈 Mejor calidad de respuestas

### De gemini-2.0-x a gemini-2.5-flash  
- ✅ Compatible automáticamente
- 📈 Límites de output superiores (8K → 65K tokens)
- 🚀 Mejor razonamiento

## Referencias

- [Documentación oficial de modelos Gemini](https://ai.google.dev/gemini-api/docs/models)
- [API de Gemini](https://ai.google.dev/gemini-api)
- [Precios de Gemini](https://ai.google.dev/pricing)
- [Google AI Studio](https://aistudio.google.com/)

## Actualización: Febrero 2026

Este documento fue actualizado el 6 de febrero de 2026 con los modelos más recientes disponibles.
