# 01. Connectivity Test Prompt

A minimal starting point for working with the OpenAI API: verify your API key works, send a single-turn completion, and inspect how the prompt/response is tokenized.

## What it does

- Connects to the OpenAI API using a key loaded from `.env`
- Presents a simple CLI menu to ask a question
- Sends the question to the `gpt-3.5-turbo-instruct` completions endpoint
- Uses `tiktoken` to break the response down into tokens and print the token count, token IDs, and decoded token strings

## Tech used

- `openai` — API client
- `tiktoken` — tokenizer
- `python-dotenv` — environment variable loading
- `colorama` — colored terminal output

## Setup

```bash
cd 01.Connectivity_Test_Prompt
python -m venv env

# Windows (PowerShell)
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy Unrestricted -Force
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
python primaryProgram.py
```

## Sample interaction

```
MENU
====
[1]- Ask a question of your choice
[2]- Exit
Enter your choice please! : 1

Type your question and press ENTER. Type 'x' to go back to the MAIN MENU.

Q: What is the capital of France?
<encoding>: 8 tokens
token integers: 8
token bytes: [...]
A:  The capital of France is Paris.
-------------------------------------------------
```

## Notes

- Model used (`gpt-3.5-turbo-instruct`) is a legacy completions-style model; newer projects in this repo use the chat completions API instead.
