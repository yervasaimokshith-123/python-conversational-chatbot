# Conversational AI Chatbot Using Python

## Project Overview

A Python-based conversational chatbot prototype designed
with prompt engineering, conversation memory, persistent
storage, configurable model settings and error handling.

The application currently operates in mock mode and
provides a foundation for future LLM API integration.

## Features

- Interactive terminal-based chatbot
- System prompt construction
- Conversation memory
- Persistent memory using JSON
- Configurable history limit
- Environment variable configuration
- Exception handling
- Automatic retry mechanism
- Exponential backoff
- Chatbot commands
- Automated unit testing

## Technologies Used

- Python
- JSON
- Python-dotenv
- Unittest
- Git
- GitHub

## Project Architecture

User Input
    |
    v
Terminal Interface (main.py)
    |
    v
Chatbot Engine (chatbot.py)
    |
    +---- Configuration (config.py)
    |
    +---- Conversation Memory (memory.py)
    |           |
    |           v
    |      JSON Storage
    |
    v
Mock Response Generation
    |
    v
Assistant Response

## Project Structure

conversational-ai-chatbot/
├── main.py
├── chatbot.py
├── memory.py
├── config.py
├── test_setup.py
├── requirements.txt
├── .env.example
├── .gitignore
├── screenshots/
└── README.md

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a configuration file:

```powershell
Copy-Item .env.example .env
```

## Run the Chatbot

```bash
python main.py
```

## Chatbot Commands

| Command | Description |
|---------|-------------|
| /help | Display available commands |
| /history | Display conversation history |
| /clear | Clear conversation history |
| /exit | Save history and exit |

## Testing

```bash
python test_setup.py
```

The project includes 11 automated tests covering
response generation, memory, persistent storage,
prompt construction and retry mechanisms.

## Project Screenshots

### Chatbot Interface

![Chatbot Interface](screenshots/chatbot_interface.png)

### Conversation Memory

![Conversation Memory](screenshots/conversation_memory.png)

### Automated Testing

![Testing](screenshots/testing.png)

## Future Enhancements

- Live LLM API integration
- Dynamic AI-generated responses
- Retrieval-Augmented Generation (RAG)
- Vector database integration
- Web-based chatbot interface
- Cloud deployment

## Conclusion

This project demonstrates the implementation of a
modular conversational chatbot architecture with
persistent memory, prompt construction, configuration
management and reliable error handling.