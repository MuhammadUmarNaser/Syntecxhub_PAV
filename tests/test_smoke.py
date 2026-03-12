import unittest

import main


class CommandRouterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.router = main.CommandRouter()

    def test_empty_command_prompts_user(self) -> None:
        result = self.router.route("   ")
        self.assertIn("type or say", result.response.lower())
        self.assertIsNone(result.action)

    def test_search_command_returns_payload(self) -> None:
        result = self.router.route("search python tkinter")
        self.assertEqual(result.action, "search_web")
        self.assertEqual(result.payload, "python tkinter")

    def test_known_desktop_app_is_mapped(self) -> None:
        result = self.router.route("open notepad")
        self.assertEqual(result.action, "open_app")
        self.assertEqual(result.payload, "notepad.exe")

    def test_microphone_check_command_is_routed(self) -> None:
        result = self.router.route("check microphone")
        self.assertEqual(result.action, "check_microphone")
        self.assertFalse(result.should_speak)

    def test_unknown_command_falls_back_cleanly(self) -> None:
        result = self.router.route("dance for me")
        self.assertIn("didn't recognize", result.response.lower())


if __name__ == "__main__":
    unittest.main()
