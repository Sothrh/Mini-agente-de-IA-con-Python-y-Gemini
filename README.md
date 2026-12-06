# Nexo | Mini agente de inteligencia artificial

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white)

**Proyecto final de Inteligencia Artificial · Sección 0710**

## Descripción

Nexo es un asistente conversacional de terminal, desarrollado en Python e integrado con la API de Google Gemini. Recibe preguntas en lenguaje natural, genera respuestas con un modelo de IA y mantiene el contexto de la conversación durante la sesión. El proyecto demuestra el consumo de una API de IA, la configuración de credenciales y la separación de responsabilidades en módulos.

### Funciones principales

- Consultas en lenguaje natural y respuestas mediante Gemini.
- Contexto conversacional mientras la aplicación permanece abierta.
- Instrucción de sistema de orientación académica, en español por defecto.
- Comandos para ayuda, reinicio y salida.
- Validación de entradas y tratamiento de errores sin mostrar claves.
- Modo demostración explícito sin conexión ni IA real.
- Pruebas unitarias con cliente simulado, sin consumir cuota.

## Tecnologías y dependencias

| Tecnología | Uso |
| --- | --- |
| Python 3.10 o posterior | Lenguaje de programación |
| google-genai | SDK oficial para comunicarse con Gemini |
| python-dotenv | Carga las variables desde un archivo privado .env |
| argparse | Procesa opciones de línea de comandos |
| unittest / unittest.mock | Pruebas unitarias |
| Git y GitHub | Control de versiones y publicación del código |

## Requisitos

- Python 3.10 o una versión posterior.
- Git para clonar el repositorio (opcional si se descarga como ZIP).
- Una cuenta de Google con acceso a Google AI Studio.
- Una API Key de Gemini válida para el modo real.
- Conexión a Internet para realizar consultas reales.

## Instalación paso a paso

### 1. Descargar el código

Desde la página del repositorio público, selecciona **Code → Download ZIP** y extrae el contenido. También puedes copiar la URL HTTPS de **Code** y ejecutar:

```bash
git clone https://github.com/Sothrh/Mini-agente-de-IA-con-Python-y-Gemini.git
cd Mini-agente-de-IA-con-Python-y-Gemini
```

Si descargaste el ZIP, abre una terminal directamente en la carpeta que contiene main.py.

### 2. Crear un entorno virtual

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si la política de PowerShell impide activar el entorno, puedes usar directamente `.\.venv\Scripts\python.exe` en lugar de `python` en los comandos posteriores.

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Obtener la API Key de Gemini

1. Abre [Google AI Studio – API Keys](https://aistudio.google.com/apikey).
2. Inicia sesión con tu cuenta de Google.
3. Crea una API Key en un proyecto permitido.
4. Copia la clave y guárdala de manera privada. No la compartas.
5. Confirma que el modelo elegido se encuentre disponible para tu cuenta. Consulta [los modelos de Gemini](https://ai.google.dev/gemini-api/docs/models) y [sus precios y cuotas](https://ai.google.dev/gemini-api/docs/pricing).

### 5. Configurar variables de entorno

Windows:

```powershell
Copy-Item .env.example .env
```

macOS / Linux:

```bash
cp .env.example .env
```

Edita el archivo .env con tu editor de texto. Usa esta estructura:

```dotenv
GEMINI_API_KEY=TU_CLAVE_AQUI
GEMINI_MODEL=gemini-3.5-flash-lite
```

Reemplaza TU_CLAVE_AQUI por tu clave real. El identificador del modelo es configurable: si no está disponible, elige uno compatible con generación de contenido de la lista oficial.

### 6. Ejecutar el proyecto

```bash
python main.py
```

Para probar la interfaz sin una clave real:

```bash
python main.py --demo
```

Ese modo devuelve respuestas simuladas; no genera respuestas de inteligencia artificial.

## Ejemplo de interacción

Ejemplo ilustrativo del modo real; la respuesta exacta puede variar:

```text
NEXO | Mini agente de inteligencia artificial
Tú > ¿Qué es la inteligencia artificial?
Nexo > Es un campo de la informática dedicado a desarrollar sistemas capaces de realizar tareas que normalmente requieren inteligencia humana.
Tú > Dame un ejemplo de lo anterior.
Nexo > Un asistente virtual que interpreta preguntas y genera respuestas.
Tú > /reiniciar
Nexo > Conversación reiniciada.
Tú > /salir
Nexo > Hasta luego.
```

| Comando | Acción |
| --- | --- |
| /ayuda | Lista los comandos disponibles |
| /reiniciar | Elimina el contexto de la conversación al crear una sesión nueva |
| /salir | Finaliza el programa |

## Estructura del proyecto

```text
mini-agente-gemini/
├── main.py             # Interfaz de terminal
├── agent.py            # Integración Gemini, sesión y errores
├── config.py           # Configuración y variables de entorno
├── requirements.txt    # Dependencias
├── .env.example        # Plantilla sin claves reales
├── .gitignore          # Exclusiones de archivos privados
├── tests/
│   └── test_agent.py   # Pruebas unitarias
└── README.md           # Documentación
```

## Arquitectura

```mermaid
flowchart TD
 A[Usuario] --> B[main.py]
 B --> C[agent.py]
 D[config.py] --> C
 C --> E[Google Gemini API]
 E --> C
 C --> B
 B --> A
```

El programa lee la entrada del usuario; el agente llama a una sesión de chat de Gemini usando el SDK, recupera el texto y lo muestra en la terminal. El contexto vive en memoria y no se guarda en disco.

## Pruebas

```bash
python -m unittest discover -s tests -v
```

Estas pruebas no requieren credenciales ni realizan llamadas externas. Verifican el modelo configurado, procesamiento de respuestas, comandos, reinicio, validación y mensajes seguros. Para comprobar el modo real, configura una clave válida y realiza una consulta desde la terminal.

## Solución de problemas

| Problema | Solución |
| --- | --- |
| ModuleNotFoundError | Instala requirements.txt en el entorno de Python utilizado |
| Error de clave o permisos | Revisa .env y la configuración en AI Studio |
| Modelo no disponible | Actualiza GEMINI_MODEL con uno compatible |
| Cuota agotada | Consulta los límites de tu cuenta y espera antes de reintentar |
| Fallo de conexión | Comprueba Internet y que Gemini API esté disponible |

## Seguridad y limitaciones

- El archivo .env real no se publica. Solo se incluye la plantilla vacía.
- Si una clave se expone, revócala y genera una nueva.
- No se guardan conversaciones en disco, pero los mensajes enviados al modo real son procesados por Google según sus condiciones.
- No introduzcas información confidencial.
- El modelo puede generar respuestas incorrectas. Verifica los datos importantes.
- El agente no navega por Internet ni ejecuta acciones externas.
- La disponibilidad, límites y costos de Gemini dependen del modelo y la cuenta.

## Referencias

- [Documentación de Gemini API](https://ai.google.dev/gemini-api/docs)
- [SDK de Google Gen AI para Python](https://github.com/googleapis/python-genai)
- [Python](https://www.python.org/)
- [Video guía de la asignación](https://www.youtube.com/watch?v=l-O3jIt6eng)

## Autor

**Ángel Gabriel Pérez Brea**  
Inteligencia Artificial · Sección 0710
