# Generative AI Learning Progress

This repository contains beginner experiments with hosted and local generative
AI models. The files are intentionally small, so each example can be understood
before moving to larger applications.

## Setup

- [x] Created a Python virtual environment directory.
- [x] Created a basic dependency list in `requirements.txt`.
- [x] Used `python-dotenv` to keep API credentials in a local `.env` file.
- [x] Added beginner setup and run instructions in `SETUP.md`.
- [ ] Add an example `.env.example` that lists variable names without secrets.
- [ ] Add a pinned `requirements.txt` or migrate to `pyproject.toml` for stable setup.

### Environment variable names used by the examples

The exact provider credentials are provider-specific. Keep the real values in
`.env`, never commit them to GitHub, and use the provider SDK only with valid keys.

## Folder Progress

### `chatModel/`

Purpose: learn how to initialize and interact with chat models.

| File | Status | What you learned |
|---|---|---|
| `gemini_chat.py` | Complete demo | Gemini chat, environment variables, terminal input |
| `grok_chat.py` | Complete demo | Groq/ChatGroq chat, terminal loop |
| `mistral_chat.py` | Complete demo | Basic Mistral chat through LangChain |
| `Chatbot.py` | Complete demo | System, human, and AI message history |
| `LocallyHuggingFaceModel.py` | Complete demo | Local TinyLlama text generation |
| `huggingface.py` | Complete demo | Hugging Face-hosted model endpoint |
| `GoodChatBotUI.py` | Complete demo | Streamlit UI, session state, tone prompts |

Important concepts to review:

- `invoke()` sends a prompt or message list to a chat model.
- `SystemMessage` sets behavior and instructions.
- `HumanMessage` represents the user's message.
- `AIMessage` represents a generated assistant message.
- Chat history is separate from model knowledge and must be stored intentionally.
- Hosted providers require API credentials and internet access.
- Local Hugging Face models require more disk space and may require sufficient RAM.

Suggested missing practice:

- [ ] Add `exit` handling to the Mistral basic chat script consistently.
- [ ] Separate chat-loop logic into reusable functions.
- [ ] Add basic try/except blocks for missing keys or API/network errors.
- [ ] Show a conversation history in the hosted Groq/Gemini examples.
- [ ] Add a Hugging Face chat template instead of raw text where needed.

### `embeddingModel/`

Purpose: learn how text becomes numeric vectors.

| File | Status | What you learned |
|---|---|---|
| `gemini_Embedding.py` | Complete demo | Gemini embeddings and vector slicing |

Concepts to review:

- Embeddings are numerical representations of text.
- `embed_query()` embeds one question or search string.
- Similar meaning does not guarantee the same vector, but generally produces closer vectors.
- Embedding vectors are useful for semantic search, clustering, classification, and RAG.

Suggested missing practice:

- [ ] Compare two embedded sentences with cosine similarity.
- [ ] Embed all text files or documents in a directory.
- [ ] Add document chunking before embedding larger text.

### `Project/`

Purpose: a direct Mistral chat loop experiment.

| File | Status | What you learned |
|---|---|---|
| `core.py` | Complete demo | Minimal hosted chat loop |

Suggested missing practice:

- [ ] Move repeated setup into a shared module.
- [ ] Merge its best chat-loop structure with `chatModel/Chatbot.py`.

### Root Files

| File | Status | Purpose |
|---|---|---|
| `test.py` | Complete check | Confirms LangChain is importable |
| `requirements.txt` | Initial setup | Lists current dependencies |
| `.gitignore` | Complete for current setup | Ignores secrets, virtual environments, caches, and editor files |

## Revision Order

1. Confirm Python and provider setup.
2. Understand `test.py` and `langchain` installation.
3. Study one hosted chat script: Gemini, Groq, or Mistral.
4. Study `Chatbot.py` to learn message history.
5. Study `GoodChatBotUI.py` to learn Streamlit and session state.
6. Compare local Hugging Face execution with hosted API execution.
7. Study embeddings before beginning semantic search or RAG.

## Recommended Next Learning Modules

- Prompt templates
- Chains
- Tools and function calling
- Retrieval-Augmented Generation (RAG)
- Vector databases
- Memory management
- Streaming responses
- Error handling and retries
- Testing and evaluation
- Deployment
