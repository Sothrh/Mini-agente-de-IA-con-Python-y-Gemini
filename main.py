"""Punto de entrada de Nexo. Ejecutar con Python 3.10 o posterior."""
import argparse
from agent import GeminiAgent, DemoAgent, friendly_error
from config import Settings

HELP = """Comandos:
  /ayuda   Muestra los comandos disponibles.
  /reiniciar   Inicia una conversación nueva.
  /salir   Cierra el programa.
Puedes escribir cualquier consulta de hasta 4000 caracteres."""

def run(agent):
    print("\n" + "=" * 50)
    print(" NEXO | Mini agente de inteligencia artificial")
    print(" Inteligencia Artificial · Sección 0710")
    print("=" * 50)
    print("Escribe /ayuda para ver los comandos.\n")
    while True:
        try:
            message = input("Tú > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nHasta luego.")
            break
        if not message:
            continue
        command = message.lower()
        if command in {"/salir", "salir", "exit", "quit"}:
            print("Nexo > Hasta luego.")
            break
        if command == "/ayuda":
            print(HELP)
            continue
        if command == "/reiniciar":
            try:
                agent.reset()
                print("Nexo > Conversación reiniciada.")
            except Exception as error:
                print("Nexo > " + friendly_error(error))
            continue
        if len(message) > 4000:
            print("Nexo > La consulta supera 4000 caracteres.")
            continue
        try:
            print("\nNexo > " + agent.ask(message) + "\n")
        except KeyboardInterrupt:
            print("\nConsulta interrumpida.")
        except Exception as error:
            print("Nexo > " + friendly_error(error))

def main():
    parser = argparse.ArgumentParser(description="Mini agente conversacional con Gemini.")
    parser.add_argument("--demo", action="store_true", help="Modo simulado sin API Key.")
    args = parser.parse_args()
    if args.demo:
        print("MODO DEMOSTRACIÓN: no se utiliza Gemini.")
        run(DemoAgent())
        return 0
    try:
        settings = Settings.load()
        agent = GeminiAgent(settings)
    except ImportError:
        print("Instala las dependencias: python -m pip install -r requirements.txt")
        return 1
    except ValueError as error:
        # Mensaje fijo para evitar exponer datos de la configuración.
        print("Revisa GEMINI_API_KEY y GEMINI_MODEL en el archivo .env.")
        return 1
    except Exception as error:
        print(friendly_error(error))
        return 1
    print("Modelo: " + settings.model)
    run(agent)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
