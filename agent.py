"""Agente conversacional con memoria durante la sesión."""
from config import Settings

INSTRUCTIONS = (
    "Eres Nexo, un mini agente académico de inteligencia artificial. "
    "Responde en español por defecto, de manera clara, responsable y organizada. "
    "Explica conceptos con ejemplos cuando ayude. Si no conoces un dato, indícalo. "
    "No afirmes haber consultado Internet ni realizado acciones externas: no tienes esas herramientas. "
    "No solicites contraseñas ni claves API."
)

class GeminiAgent:
    def __init__(self, settings: Settings, client=None):
        self.settings = settings
        if client is None:
            from google import genai
            # El SDK recibe la clave exclusivamente desde la configuración privada.
            client = genai.Client(api_key=settings.api_key)
        self.client = client
        self.reset()

    def reset(self):
        self.chat = self.client.chats.create(
            model=self.settings.model,
            config={"system_instruction": INSTRUCTIONS, "temperature": 0.7},
        )

    def ask(self, message: str) -> str:
        message = message.strip()
        if not message:
            raise ValueError("Escribe una pregunta antes de enviarla.")
        if len(message) > 4000:
            raise ValueError("La consulta supera 4000 caracteres.")
        result = self.chat.send_message(message)
        return result.text or "No recibí una respuesta de texto. Intenta reformular la pregunta."

class DemoAgent:
    """Simulador local para comprobar la interfaz, no utiliza un modelo de IA."""
    def reset(self):
        pass

    def ask(self, message: str) -> str:
        if not message.strip() or len(message.strip()) > 4000:
            raise ValueError("Escribe una consulta de entre 1 y 4000 caracteres.")
        return "Respuesta simulada: la interfaz recibió tu consulta correctamente. Desactiva --demo para utilizar Gemini."

def friendly_error(error: Exception) -> str:
    """No imprime excepciones completas porque pueden contener datos sensibles."""
    code = getattr(error, "code", None) or getattr(error, "status_code", None)
    if str(code) in {"429", "RESOURCE_EXHAUSTED"}:
        return "Se alcanzó la cuota. Espera un momento o revisa los límites de tu cuenta."
    if str(code) in {"400", "401", "403", "UNAUTHENTICATED", "PERMISSION_DENIED"}:
        return "La API rechazó la solicitud. Revisa la clave, permisos y configuración."
    if str(code) in {"404", "NOT_FOUND"}:
        return "El modelo no está disponible. Revisa GEMINI_MODEL en tu archivo .env."
    return "No se pudo obtener una respuesta. Comprueba la conexión y vuelve a intentarlo."
