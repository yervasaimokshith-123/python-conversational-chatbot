import time

from config import (
    APP_MODE,
    SYSTEM_PROMPT,
    TEMPERATURE,
    MAX_OUTPUT_TOKENS,
    MAX_RETRIES
)

from memory import ConversationMemory


class AIChatbot:

    def __init__(self):
        self.mode = APP_MODE
        self.system_prompt = SYSTEM_PROMPT
        self.temperature = TEMPERATURE
        self.max_output_tokens = MAX_OUTPUT_TOKENS
        self.max_retries = MAX_RETRIES
        self.memory = ConversationMemory()

    def build_prompt(self, user_input):

        history = self.memory.get_history()

        conversation = ""

        for message in history:
            conversation += (
                f"{message['role']}: "
                f"{message['content']}\n"
            )

        prompt = f"""
System Instructions:
{self.system_prompt}

Conversation History:
{conversation}

User Question:
{user_input}

Assistant Response:
"""
        return prompt

    def request_response(self, user_input):

        if self.mode == "mock":
            return self.mock_response(user_input)

        raise RuntimeError("Live API connection is not configured.")

    def generate_response(self, user_input):

        if not user_input.strip():
            return "Please enter a valid question."

        prompt = self.build_prompt(user_input)

        for attempt in range(self.max_retries + 1):

            try:
                response = self.request_response(user_input)
                break

            except (ConnectionError, TimeoutError):

                if attempt == self.max_retries:
                    return "Unable to generate a response. Please try again later."

                delay = 2 ** attempt

                print(f"Temporary error. Retrying in {delay} seconds...")

                time.sleep(delay)

            except Exception as error:

                print(f"Error: {error}")

                return "Something went wrong."

        self.memory.add_user_message(user_input)
        self.memory.add_assistant_message(response)

        return response

    def mock_response(self, user_input):

        text = user_input.lower().strip()

        if text.startswith("my name is "):

            name = user_input[11:].strip().rstrip(".")

            return f"Hello {name}! Nice to meet you."

        elif "what is my name" in text:

            history = self.memory.get_history()

            for message in reversed(history):

                if message["role"] == "user":

                    content = message["content"]

                    if content.lower().startswith("my name is "):

                        name = content[11:].strip().rstrip(".")

                        return f"Your name is {name}."

            return "You have not told me your name yet."

        elif text in ["hello", "hi", "hey"]:
            return "Hello! How can I help you today?"

        elif "python" in text:
            return "Python is a high-level programming language."

        elif "machine learning" in text:
            return "Machine Learning allows computers to learn from data."

        elif "generative ai" in text:
            return "Generative AI creates new content such as text, images and code."

        else:
            return f"You asked: {user_input}"