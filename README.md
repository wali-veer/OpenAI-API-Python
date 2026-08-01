# OpenAI API — Python Projects

A hands-on collection of Python projects exploring the OpenAI API, built while transitioning from a 20+ year background in SRE / Platform Engineering into applied AI/ML engineering. Each numbered folder is a self-contained project that builds on the last — starting from a basic completions call and working up to a Retrieval-Augmented Generation (RAG) chatbot with a custom knowledge base.

> Author: [Veeresh Wali](https://veereshwali.in) — Senior SRE / Platform Engineering leader (ex-JPMorgan Chase, Deutsche Bank) exploring AI/ML engineering.

---

## Table of Contents

| # | Project | What it demonstrates |
|---|---------|----------------------|
| [01](./01.Connectivity_Test_Prompt) | Connectivity Test Prompt | First OpenAI API call, tokenization with `tiktoken`, CLI Q&A loop |
| [02](./02.Coversational_prompts) | Conversational Prompts | Multi-turn chat completions with persisted message history |
| [03](./03.StreamLit_Browser_ChatBot) | Streamlit Browser Chatbot | Browser-based chatbot with a persona system prompt and content moderation |
| [04](./04.imageGeneration_imageCollection) | Image Generation Gallery | DALL·E 3 image generation, download, and a Streamlit gallery viewer |
| [05](./05.whisper_translate_Translate_ASR) | Whisper Transcription & Translation | Audio transcription and translation with OpenAI Whisper, served via Streamlit |
| [06](./06.functionCall_extendLLM_trainedCapability) | Function Calling — Weather Assistant | Extending an LLM with real-world data using OpenAI function calling + OpenWeatherMap API |
| [07](./07.Chatbot_RAG_customKB_LangChain) | RAG Chatbot with Custom Knowledge Base | Retrieval-Augmented Generation over a custom FAQ knowledge base using LangChain + Chroma |

Each project folder has its own `README.md` with setup steps, what the code does, and sample output.

---

## Why this repo

These projects were built as a structured, progressive way to learn the OpenAI API — starting from raw completions and tokenization, then moving through chat, multimodal (vision/audio), function calling, and finally RAG. The later projects (06, 07) intentionally borrow patterns from an SRE/Platform Engineering background — e.g. the RAG demo's knowledge base is modeled as a payments-platform FAQ (SLOs, MTTR, FinOps, DR/RTO-RPO) rather than a generic dataset, to reflect real operational domains.

## Tech Stack

- **Language:** Python 3.10+
- **LLM Provider:** [OpenAI API](https://platform.openai.com/docs) (chat completions, completions, images, moderations, Whisper)
- **Frameworks/Libraries:** Streamlit, LangChain, ChromaDB, `python-dotenv`, `tiktoken`, `colorama`, `requests`, `Pillow`
- **External API:** [OpenWeatherMap](https://openweathermap.org/api) (used in project 06)

## Prerequisites

- Python 3.10 or later
- An [OpenAI API key](https://platform.openai.com/api-keys)
- An [OpenWeatherMap API key](https://openweathermap.org/api) (only required for project 06)

## General Setup

Each project has its own `requirements.txt`, so install dependencies per-project rather than for the whole repo at once.

```bash
# Clone the repo
git clone https://github.com/wali-veer/OpenAI-API-Python.git
cd OpenAI-API-Python

# Create and activate a virtual environment
python -m venv env

# Windows (PowerShell)
.\env\Scripts\activate

# macOS/Linux
source env/bin/activate

# Move into the project you want to run and install its dependencies
cd 01.Connectivity_Test_Prompt
pip install -r requirements.txt
```

### Environment variables

Every project loads credentials via `python-dotenv`. Create a `.env` file in the project folder you're running (see `.env.example` at the repo root for the variables used across projects):

```bash
OPENAI_API_KEY=your_openai_api_key_here
WEATHER_API_KEY=your_openweathermap_api_key_here   # only needed for project 06
```

**Never commit your `.env` file.** It's already excluded via `.gitignore`.

## Running a Project

Each folder's `README.md` has exact run instructions. In general:

```bash
cd 0X.project_folder
python mainProgram.py        # CLI projects
# or
streamlit run mainCode.py    # Streamlit projects
```

## Repository Structure

```
OpenAI-API-Python/
├── 01.Connectivity_Test_Prompt/
├── 02.Coversational_prompts/
├── 03.StreamLit_Browser_ChatBot/
├── 04.imageGeneration_imageCollection/
├── 05.whisper_translate_Translate_ASR/
├── 06.functionCall_extendLLM_trainedCapability/
├── 07.Chatbot_RAG_customKB_LangChain/
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Roadmap

- [ ] Add automated tests per project
- [ ] Containerize the Streamlit apps (Dockerfile)
- [ ] Add a project combining function calling + RAG
- [ ] CI workflow for linting

## License

This project is licensed under the [MIT License](./LICENSE).

## Contact

- Portfolio: [veereshwali.in](https://veereshwali.in)
- LinkedIn: <!-- add your LinkedIn profile URL here -->
- GitHub: [@wali-veer](https://github.com/wali-veer)
