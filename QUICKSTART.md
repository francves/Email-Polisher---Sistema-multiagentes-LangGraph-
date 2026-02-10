# Inicio Rápido - Email Polisher

Guía para ejecutar el proyecto en 5 minutos.

## Paso 1: Verificar Python (30 segundos)

```bash
python --version
```

Necesitas Python 3.10 o superior.

## Paso 2: Instalar Dependencias (1-2 minutos)

```bash
# Opcional pero recomendado: crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## Paso 3: Configurar API Key (1 minuto)

1. Ve a https://makersuite.google.com/app/apikey
2. Crea una API key (gratis, sin tarjeta)
3. Copia el archivo de ejemplo:

```bash
# Windows PowerShell:
copy .env.example .env

# macOS/Linux/Git Bash:
cp .env.example .env
```

4. Edita `.env` y pega tu API key:

```
GOOGLE_API_KEY=tu_api_key_aqui
```

## Paso 4: Ejecutar la Aplicación (30 segundos)

```bash
streamlit run app.py
```

Tu navegador se abrirá automáticamente en `http://localhost:8501`

## Paso 5: Probar (1 minuto)

En la interfaz web, escribe:

```
Dile a mi jefe que no voy mañana porque estoy enfermo
```

Presiona **"✨ Pulir correo"** y espera unos segundos.

¡Listo! Deberías ver un correo profesional generado.

---

## Prueba Alternativa: CLI

Si prefieres probar sin interfaz web:

```bash
python test_cli.py
```

Selecciona un ejemplo o escribe tu propio texto.

---

## Estructura de Archivos Creada

```
proyecto-agentes/
├── app.py                  # Interfaz Streamlit (INICIA AQUÍ)
├── test_cli.py            # Prueba sin interfaz web
├── requirements.txt       # Dependencias Python
├── .env                   # Tu API key (NO compartir)
├── .env.example          # Plantilla de configuración
│
├── src/                   # Código fuente del sistema
│   ├── state.py          # Definición del estado del grafo
│   ├── nodes.py          # Los 3 agentes (redactor, revisor, reescritor)
│   ├── prompts.py        # Templates de prompts
│   └── graph.py          # Construcción del grafo LangGraph
│
├── README.md             # Documentación principal
├── INSTALL.md            # Guía de instalación detallada
├── ARCHITECTURE.md       # Arquitectura técnica
├── FAQ.md                # Preguntas frecuentes
├── examples.txt          # 50+ ejemplos de instrucciones
└── QUICKSTART.md         # Este archivo
```

---

## Próximos Pasos

### Personalizar

- **Cambiar modelo**: En la barra lateral, selecciona entre:
  - `gemini-2.5-flash` (por defecto, recomendado)
  - `gemini-2.5-flash-lite` (más rápido)
  - `gemini-2.5-pro` (más capaz)
  - `gemini-3-flash-preview` o `gemini-3-pro-preview` (generación 3)
- **Ajustar iteraciones**: Usa el slider para cambiar el máximo (1-5)
- **Modificar prompts**: Edita `src/prompts.py` para cambiar el estilo

### Aprender Más

- Lee [README.md](README.md) para entender cómo funciona
- Revisa [ARCHITECTURE.md](ARCHITECTURE.md) para detalles técnicos
- Explora [examples.txt](examples.txt) para ideas de uso
- Consulta [FAQ.md](FAQ.md) si tienes problemas

### Desarrollar

El código está bien estructurado y comentado:

1. **Estado**: `src/state.py` - Define qué información se comparte
2. **Prompts**: `src/prompts.py` - Instrucciones para cada agente
3. **Nodos**: `src/nodes.py` - Lógica de cada agente
4. **Grafo**: `src/graph.py` - Cómo se conectan los agentes
5. **UI**: `app.py` - Interfaz de usuario

---

## Solución de Problemas Rápidos

### "No module named 'langgraph'"
```bash
pip install -r requirements.txt
```

### "No se encontró GOOGLE_API_KEY"
Verifica que el archivo `.env` existe y tiene tu API key.

### Puerto 8501 en uso
```bash
streamlit run app.py --server.port 8502
```

### Más ayuda
Lee [FAQ.md](FAQ.md) para problemas comunes.

---

## Comandos Útiles

```bash
# Ver versión de dependencias instaladas
pip list

# Actualizar todas las dependencias
pip install --upgrade -r requirements.txt

# Ejecutar en otro puerto
streamlit run app.py --server.port 8502

# Ver logs más detallados de Streamlit
streamlit run app.py --logger.level=debug

# Desactivar entorno virtual cuando termines
deactivate
```

---

## Ejemplos de Uso Rápido

Prueba estos en la interfaz:

1. **Con el jefe**: "Dile a mi jefe que necesito hablar urgente sobre el proyecto"
2. **Con el equipo**: "Avisa que la reunión de hoy se cancela"
3. **Con un colega**: "Pídele a Juan el reporte que me debe"
4. **Con un cliente**: "Notifica que el pedido llegará con un día de retraso"

Más ejemplos en [examples.txt](examples.txt)

---

## Características Destacadas

✨ **Mejora Iterativa**: El correo se perfecciona automáticamente hasta 3 veces

📊 **Evaluación Multi-dimensional**: Profesionalismo, empatía y gramática

🎨 **Interfaz Moderna**: Diseño limpio con Streamlit

🔄 **Historial de Versiones**: Ve cómo evoluciona el correo en cada iteración

⚡ **Rápido**: Resultados en 5-15 segundos

🌐 **Multi-idioma**: Funciona en español, inglés y más

💰 **Gratis**: Usa el tier gratuito de Google Gemini

---

## ¿Necesitas Ayuda?

1. **Instalación**: Lee [INSTALL.md](INSTALL.md)
2. **Uso**: Lee [README.md](README.md)
3. **Problemas**: Lee [FAQ.md](FAQ.md)
4. **Arquitectura**: Lee [ARCHITECTURE.md](ARCHITECTURE.md)
5. **Ejemplos**: Lee [examples.txt](examples.txt)

---

¡Disfruta puliendo tus correos! ✨
