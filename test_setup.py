import unittest
import tempfile
from pathlib import Path
from unittest.mock import Mock, patch

import memory
from chatbot import AIChatbot


class TestChatbot(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.history_patch = patch.object(
            memory,
            "HISTORY_FILE",
            str(Path(self.temp_dir.name) / "test_history.json")
        )

        self.history_patch.start()

        self.chatbot = AIChatbot()

    def tearDown(self):

        self.history_patch.stop()
        self.temp_dir.cleanup()

    # Test 1: Greeting
    def test_greeting(self):

        response = self.chatbot.generate_response("Hello")

        self.assertEqual(
            response,
            "Hello! How can I help you today?"
        )

    # Test 2: Response generation
    def test_response_generation(self):

        response = self.chatbot.generate_response(
            "What is Python?"
        )

        self.assertIn("programming language", response)

    # Test 3: Empty input
    def test_empty_input(self):

        response = self.chatbot.generate_response("")

        self.assertEqual(
            response,
            "Please enter a valid question."
        )

    # Test 4: Prompt generation
    def test_prompt_generation(self):

        prompt = self.chatbot.build_prompt("What is Python?")

        self.assertIn("System Instructions:", prompt)
        self.assertIn("What is Python?", prompt)

    # Test 5: Conversation memory
    def test_conversation_memory(self):

        self.chatbot.generate_response("My name is Rahul.")

        response = self.chatbot.generate_response(
            "What is my name?"
        )

        self.assertEqual(response, "Your name is Rahul.")

    # Test 6: Persistent memory
    def test_persistent_memory(self):

        self.chatbot.generate_response("My name is Rahul.")

        new_chatbot = AIChatbot()

        response = new_chatbot.generate_response(
            "What is my name?"
        )

        self.assertEqual(response, "Your name is Rahul.")

    # Test 7: Clear history
    def test_clear_history(self):

        self.chatbot.generate_response("Hello")

        self.chatbot.memory.clear_history()

        self.assertEqual(
            len(self.chatbot.memory.get_history()), 0
        )

        new_chatbot = AIChatbot()

        self.assertEqual(
            len(new_chatbot.memory.get_history()), 0
        )

    # Test 8: History limit
    def test_history_limit(self):

        for i in range(15):
            self.chatbot.generate_response("Hello")

        self.assertEqual(
            len(self.chatbot.memory.get_history()),
            memory.MAX_HISTORY_MESSAGES
        )

    # Test 9: Retry mechanism
    def test_retry_mechanism(self):

        self.chatbot.request_response = Mock(
            side_effect=[
                ConnectionError("Connection failed"),
                TimeoutError("Request timed out"),
                "Success"
            ]
        )

        with patch("chatbot.time.sleep") as mock_sleep:

            response = self.chatbot.generate_response("Hello")

            self.assertEqual(response, "Success")

            self.assertEqual(
                self.chatbot.request_response.call_count, 3
            )

            self.assertEqual(
                [call.args[0] for call in mock_sleep.call_args_list],
                [1, 2]
            )

    # Test 10: Maximum retry failure
    def test_max_retry_failure(self):

        self.chatbot.request_response = Mock(
            side_effect=ConnectionError("Connection failed")
        )

        with patch("chatbot.time.sleep"):

            response = self.chatbot.generate_response("Hello")

            self.assertIn(
                "Unable to generate a response",
                response
            )

            self.assertEqual(
                self.chatbot.request_response.call_count,
                self.chatbot.max_retries + 1
            )

    # Test 11: Unexpected error
    def test_unexpected_error(self):

        self.chatbot.request_response = Mock(
            side_effect=ValueError("Unexpected error")
        )

        response = self.chatbot.generate_response("Hello")

        self.assertEqual(response, "Something went wrong.")


if __name__ == "__main__":

    unittest.main(verbosity=2)