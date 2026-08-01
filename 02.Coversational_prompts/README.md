# 02. Conversational Prompts

A step up from a single-turn completion: this project maintains conversation history across turns using the chat completions API, so the model has context from earlier in the session.

## What it does

- Initializes a conversation with a system message (`"You are an helpful assistant"`)
- Sends each user message to `gpt-3.5-turbo` via `chat.completions.create`
- Appends both the user's message and the model's reply to a running `messages` list, so each new call includes the full conversation history
- Runs as a simple CLI chat loop with a menu to start or exit a chat

## Tech used

- `openai` — chat completions API
- `python-dotenv` — environment variable loading
- `colorama` — colored terminal output

## Setup

```bash
cd 02.Coversational_prompts
python -m venv env

# Windows (PowerShell)
.\env\Scripts\activate

# macOS/Linux
source env/bin/activate

pip install openai python-dotenv colorama
```

> Note: this folder doesn't ship its own `requirements.txt` — install the packages above, or copy `requirements.txt` from `01.Connectivity_Test_Prompt`.

Create a `.env` file in this folder:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

## Run

```bash
python mainCode.py
```

## Sample interaction

```
----------------------------------------

      WELCOME TO MY OPEN- AI CHATBOT

----------------------------------------

================ MENU ================

[1]- Start Chat
[2]- Exit
Enter your choice: 1
to end chat, type 'x'

      NEW CHAT
---------------------
You: What's a good name for a cat?
Bot: How about Luna, Milo, or Whiskers?
You: I like Milo, why is it a good fit?
Bot: Milo is short, easy to call out, and has a friendly, playful sound...
```

## How it works

Each call to `generate_chat_completion()` appends the new user message to the shared `messages` list before calling the API, and appends the model's reply afterward — this is what gives the bot memory of the conversation within a session (it resets when the program restarts).
