from chatbot import AIChatbot
from config import APP_NAME, APP_MODE


def show_help():

    print("\nAvailable Commands:")
    print("/help    - Show available commands")
    print("/history - Show conversation history")
    print("/clear   - Clear conversation history")
    print("/exit    - Exit the chatbot")


def show_history(chatbot):

    history = chatbot.memory.get_history()

    if not history:
        print("\nNo conversation history available.")
        return

    print("\n===== CONVERSATION HISTORY =====")

    for message in history:

        role = message["role"]
        content = message["content"]

        if role == "user":
            print("You:", content)

        else:
            print("AI:", content)

    print("=" * 35)


def main():

    chatbot = AIChatbot()

    print("=" * 50)
    print(APP_NAME.upper())
    print("=" * 50)

    print("Mode:", APP_MODE)
    print("Conversation Memory: Enabled")
    print("Persistent Memory: Enabled")
    print("Error Handling: Enabled")
    print("Chatbot Commands: Enabled")

    print("Loaded Messages:", len(chatbot.memory.get_history()))

    print("Type '/help' to view available commands.")
    print("-" * 50)

    try:

        while True:

            user_input = input("\nYou: ").strip()

            command = user_input.lower()

            if not user_input:
                print("Please enter a valid question.")
                continue

            try:

                if command in ["/exit", "exit"]:
                    break

                elif command == "/help":
                    show_help()
                    continue

                elif command == "/history":
                    show_history(chatbot)
                    continue

                elif command == "/clear":
                    chatbot.memory.clear_history()
                    print("Conversation history cleared successfully.")
                    continue

                elif command.startswith("/"):
                    print("Invalid command. Type '/help'.")
                    continue

                response = chatbot.generate_response(user_input)

                print("AI:", response)

            except Exception as error:

                print("Error:", error)

    except (KeyboardInterrupt, EOFError):

        print("\nChatbot interrupted.")

    finally:

        try:
            chatbot.memory.save_history()
            print("\nConversation saved successfully.")

        except OSError:
            print("\nUnable to save conversation history.")

        print("Chatbot closed successfully.")


if __name__ == "__main__":
    main()