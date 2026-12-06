import unittest
from unittest.mock import Mock, patch
from agent import GeminiAgent, DemoAgent, friendly_error
from config import Settings
from main import run

class AgentTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock()
        self.agent = GeminiAgent(Settings("test-key"), client=self.client)

    def test_initializes_model(self):
        self.client.chats.create.assert_called_once()
        self.assertEqual(self.client.chats.create.call_args.kwargs["model"], "gemini-3.5-flash-lite")

    def test_response(self):
        self.client.chats.create.return_value.send_message.return_value.text = "Respuesta de prueba"
        self.assertEqual(self.agent.ask(" Hola "), "Respuesta de prueba")
        self.client.chats.create.return_value.send_message.assert_called_with("Hola")

    def test_reset(self):
        self.agent.reset()
        self.assertEqual(self.client.chats.create.call_count, 2)

    def test_empty_and_long(self):
        for value in (" ", "x" * 4001):
            with self.assertRaises(ValueError):
                self.agent.ask(value)

    def test_no_text(self):
        self.client.chats.create.return_value.send_message.return_value.text = None
        self.assertIn("reformular", self.agent.ask("Hola"))

    def test_error_is_safe(self):
        error = Exception("clave muy secreta")
        error.code = 429
        self.assertIn("cuota", friendly_error(error))
        self.assertNotIn("secreta", friendly_error(error))

    def test_demo(self):
        self.assertIn("simulada", DemoAgent().ask("Hola"))

    @patch("builtins.input", side_effect=["/ayuda", "/reiniciar", "Hola", "/salir"])
    @patch("builtins.print")
    def test_cli(self, mock_print, mock_input):
        agent = Mock()
        agent.ask.return_value = "Hola"
        run(agent)
        agent.reset.assert_called_once()
        agent.ask.assert_called_once_with("Hola")

if __name__ == "__main__":
    unittest.main()
