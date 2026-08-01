# 03. Streamlit Browser Chatbot

A browser-based chatbot built with [Streamlit](https://streamlit.io/generative-ai), extending the conversational pattern from project 02 with a specialized persona and content moderation.

## What it does

- Runs a chat UI in the browser via Streamlit
- Uses a system prompt that gives the assistant a persona: a health and healthy-lifestyle advisor that responds in 3–4 bullet points
- Moderates every user input via the OpenAI [moderations endpoint](https://developers.openai.com/api/docs/guides/moderation) before sending it to the model, and declines to respond if the input is flagged
- Maintains conversation history in-memory for the session and prints it to the terminal for debugging (separate from the browser display)

## Tech used

- `streamlit` — browser UI
- `openai` — chat completions + moderations API
- `python-dotenv` — environment variable loading
- `colorama` — colored terminal output (server-side logs)

## Setup

```bash
cd 03.StreamLit_Browser_ChatBot
python -m venv env

# Windows (PowerShell)
.\env\Scripts\activate

# macOS/Linux
source env/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in this folder:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

## Run

```bash
streamlit run mainCode.py
```

This opens the app in your default browser (typically `http://localhost:8501`).

## How it works

- `handler.py` contains the OpenAI integration: `moderate()` checks the input, `generate_chat_completion()` sends the (unflagged) conversation to `gpt-3.5-turbo` and returns the reply
- `mainCode.py` is the Streamlit front end: a form captures the user's prompt, shows a spinner while waiting, and displays the response

## Notes

- The persona (`MESSAGE_SYSTEM`) can be swapped for any other domain expert — the moderation + chat pattern here is reusable as a template for other Streamlit chatbots.
