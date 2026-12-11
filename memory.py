import json
import os

from config import MAX_HISTORY_MESSAGES, HISTORY_FILE


class ConversationMemory:

    def __init__(self):
        self.messages = []
        self.load_history()

    def add_user_message(self, message):
        self.messages.append({
            "role": "user",
            "content": message
        })

    def add_assistant_message(self, message):
        self.messages.append({
            "role": "assistant",
            "content": message
        })

        self.limit_history()
        self.save_history()

    def get_history(self):
        return self.messages.copy()

    def limit_history(self):
        self.messages = self.messages[-MAX_HISTORY_MESSAGES:]

    def save_history(self):

        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(
                self.messages,
                file,
                indent=4,
                ensure_ascii=False
            )

    def load_history(self):

        if os.path.exists(HISTORY_FILE):

            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                    data = json.load(file)

                self.messages = data if isinstance(data, list) else []
                self.limit_history()

            except json.JSONDecodeError:
                print("Invalid history file. Starting with empty memory.")
                self.messages = []

        else:
            self.messages = []

    def clear_history(self):
        self.messages = []
        self.save_history()