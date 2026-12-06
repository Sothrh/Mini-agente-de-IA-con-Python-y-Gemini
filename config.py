"""Configuración del agente sin exponer credenciales."""
import os
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Settings:
    api_key: str
    model: str = "gemini-3.5-flash-lite"

    @classmethod
    def load(cls):
        from dotenv import load_dotenv
        load_dotenv(Path(__file__).resolve().parent / ".env", override=False)
        key = os.getenv("GEMINI_API_KEY", "").strip()
        model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
        if not key or key in {"TU_CLAVE_AQUI", "tu_clave_aqui"}:
            raise ValueError("Configura GEMINI_API_KEY en el archivo .env antes de iniciar.")
        if not model:
            raise ValueError("GEMINI_MODEL no puede estar vacío.")
        return cls(api_key=key, model=model)
