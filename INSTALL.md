# Guía de Instalación - Email Polisher

Esta guía te ayudará a configurar el proyecto paso a paso.

## Requisitos Previos

- Python 3.10 o superior
- pip (gestor de paquetes de Python)
- Una API key de Google Gemini

## Paso 1: Verificar Python

Abre una terminal y verifica tu versión de Python:

```bash
python --version
```

Deberías ver algo como `Python 3.10.x` o superior.

## Paso 2: Clonar o Descargar el Proyecto

Si ya tienes el proyecto, navega a su directorio:

```bash
cd proyecto-agentes
```

## Paso 3: Crear un Entorno Virtual (Recomendado)

Es buena práctica usar un entorno virtual para aislar las dependencias:

### En Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### En macOS/Linux:
```bash
python -m venv venv
source venv/bin/activate
```

Verás que tu prompt cambia para indicar que el entorno virtual está activo.

## Paso 4: Instalar Dependencias

Con el entorno virtual activo, instala las dependencias:

```bash
pip install -r requirements.txt
```

Esto instalará:
- LangGraph (orquestación de agentes)
- LangChain Google GenAI (integración con Gemini)
- Streamlit (interfaz web)
- Pydantic (validación de datos)
- python-dotenv (variables de entorno)

## Paso 5: Obtener una API Key de Google

1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Inicia sesión con tu cuenta de Google
3. Haz clic en "Create API Key"
4. Copia la API key generada

**Importante**: Mantén tu API key en secreto. No la compartas ni la subas a repositorios públicos.

## Paso 6: Configurar Variables de Entorno

1. Copia el archivo de ejemplo:

```bash
cp .env.example .env
```

En Windows PowerShell:
```powershell
copy .env.example .env
```

2. Abre el archivo `.env` con tu editor de texto favorito
3. Reemplaza `tu_api_key_aqui` con tu API key real:

```
GOOGLE_API_KEY=AIzaSyC...tu_key_real_aqui
```

4. Guarda el archivo

## Paso 7: Probar la Instalación

### Opción A: Prueba desde CLI

Ejecuta el script de prueba:

```bash
python test_cli.py
```

Deberías ver el menú de ejemplos. Selecciona uno o escribe tu propio texto.

### Opción B: Iniciar la Interfaz Web

```bash
streamlit run app.py
```

Tu navegador debería abrirse automáticamente en `http://localhost:8501`.

Si no se abre automáticamente, abre manualmente esa URL en tu navegador.

## Verificación de Éxito

Si todo está configurado correctamente:

1. La interfaz de Streamlit carga sin errores
2. No ves mensajes de error sobre `GOOGLE_API_KEY`
3. Puedes ingresar texto y recibir un correo pulido

## Solución de Problemas

### Error: "No se encontró GOOGLE_API_KEY"

- Verifica que el archivo `.env` existe en la raíz del proyecto
- Verifica que la API key está correctamente escrita en el archivo
- Asegúrate de que no hay espacios extras alrededor del `=`

### Error: ModuleNotFoundError

- Verifica que el entorno virtual está activado
- Re-ejecuta `pip install -r requirements.txt`

### Error de API: "API key not valid"

- Verifica que copiaste la API key completa
- Genera una nueva API key en Google AI Studio
- Asegúrate de que tu cuenta de Google tiene acceso a Gemini API

### El puerto 8501 está en uso

Si ves un error de que el puerto ya está en uso:

```bash
streamlit run app.py --server.port 8502
```

Esto ejecutará la app en el puerto 8502.

## Próximos Pasos

Una vez instalado:

1. Lee el [README.md](README.md) para entender cómo funciona el sistema
2. Prueba con diferentes tipos de instrucciones
3. Ajusta la configuración en la barra lateral de Streamlit
4. Explora el código en el directorio `src/` para entender la arquitectura

## Desactivar el Entorno Virtual

Cuando termines de trabajar con el proyecto:

```bash
deactivate
```

## Actualizar Dependencias

Para actualizar las dependencias a las últimas versiones:

```bash
pip install --upgrade -r requirements.txt
```

## Soporte

Si encuentras problemas no cubiertos en esta guía, revisa:

- Los logs en la terminal donde ejecutaste el comando
- La documentación de [LangGraph](https://langchain-ai.github.io/langgraph/)
- La documentación de [Google AI Studio](https://ai.google.dev/)
