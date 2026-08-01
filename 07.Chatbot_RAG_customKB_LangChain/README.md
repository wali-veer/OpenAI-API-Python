# 07. RAG Chatbot with Custom Knowledge Base

A Retrieval-Augmented Generation (RAG) chatbot that answers questions grounded in a custom knowledge base, using [LangChain](https://docs.langchain.com/oss/python/langchain/rag) and [Chroma](https://reference.langchain.com/python/integrations/langchain_chroma/) as the vector store. The demo knowledge base is a fictional "Enterprise Payments Platform" FAQ, modeled on real SRE/Platform Engineering concerns — architecture, SLOs/MTTR, security & compliance, DevOps automation, and FinOps.

## What it does

- Loads a plain-text FAQ document (`docs/knolwledgeBase.txt`)
- Splits it into chunks with `CharacterTextSplitter`
- Embeds the chunks with OpenAI embeddings and stores them in a local Chroma vector store
- On each query, retrieves the most relevant chunks and passes them as context to a prompt template, answered by `gpt-4o-mini`
- Exposes both a CLI loop (`mainProgram.py`) and a Streamlit chat UI (`aiAppInvoke.py`)

## Tech used

- `langchain`, `langchain_openai`, `langchain_community`, `langchain_text_splitters`, `langchain_core` — RAG pipeline
- `chromadb` — vector store
- `streamlit`, `streamlit-chat` — browser chat UI
- `openai` — embeddings + chat completions
- `python-dotenv` — environment variable loading

## Setup

```bash
cd 07.Chatbot_RAG_customKB_LangChain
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

**CLI mode:**

```bash
python mainProgram.py
```

**Streamlit mode:**

```bash
streamlit run aiAppInvoke.py
```

## Sample interaction

```
You: What are the SLAs for the platform?
Bot: The core transaction services have a 99.95% availability SLA.

You: What is the DR RTO and RPO?
Bot: The recovery time objective (RTO) is 1 hour and the recovery point objective (RPO) is 15 minutes.
```

## How it works

1. `load_documents()` reads and chunks the knowledge base text file.
2. `load_embeddings()` embeds each chunk with OpenAI embeddings and builds a Chroma retriever.
3. `generate_response()` builds a LangChain Expression Language (LCEL) chain: retriever → prompt template → chat model → string output parser.
4. `query()` ties it together as the single entry point used by both the CLI and the Streamlit app.

## Notes

- The vector store is rebuilt from scratch on every run (`Chroma.from_documents`) rather than persisted to disk — fine for a demo, but worth changing to a persisted Chroma client for larger knowledge bases.
- Swap `docs/knolwledgeBase.txt` for your own FAQ/knowledge base to adapt this to a different domain.
