# Local Setup and Run Guide

Use this file whenever you return to this project. It explains what each setup
step does and the commands needed to run the learning files on Windows.

## What is needed and why

| Item | Why it is needed |
|---|---|
| Python | Runs the `.py` files |
| `uv` | Creates and manages the project environment and installs dependencies quickly |
| Virtual environment | Keeps this project's Python packages separate from other projects |
| `requirements.txt` | Lists the Python packages used by this repository |
| Transformers and PyTorch | Run the local Hugging Face model example |
| `.env` | Stores private API keys without putting them directly in source code |
| Streamlit | Runs `GoodChatBotUI.py` in a browser |

You do not need `uv` strictly. It is used here because it is faster and easier
for beginners than managing separate environment commands manually.

## Recommended setup with uv

Open PowerShell in the repository folder:

```text
C:\Users\ASUS\Desktop\Generative AI
```

### 1. Install uv

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen VS Code or PowerShell if the `uv` command is not recognized.
Check that it is available:

```powershell
uv --version
```

### 2. Create the project environment

For this existing repository, create a `.venv` environment with `uv`:

```powershell
uv venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

You will know it is active when the terminal prompt starts with `(.venv)`.

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install packages

Install the packages listed in `requirements.txt`:

```powershell
uv pip install -r requirements.txt
```

This command reads `requirements.txt` and installs the libraries needed by the
chat, embedding, LangChain, and Streamlit examples.

### 4. Create the .env file

Create a file named `.env` in the repository root. It must remain private and
is already ignored by Git.

Add only the keys that you use:

```text
GEMINI_API_KEY=your_gemini_key_here
GROQ_API_KEY=your_groq_key_here
MISTRAL_API_KEY=your_mistral_key_here
HUGGINGFACEHUB_ACCESS_TOKEN=your_huggingface_token_here
```

The `.env` file is needed because API keys should not be copied directly into
Python files or uploaded to GitHub. `load_dotenv()` reads the values and makes
them available to the provider SDK.

Never share or commit a real API key.

## Run the Python files

Activate the environment first if it is not already active:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run one terminal chat file:

```powershell
python test.py
python .\chatModel\gemini_chat.py
python .\chatModel\grok_chat.py
python .\chatModel\mistral_chat.py
python .\chatModel\Chatbot.py
```

Type `exit` to stop most terminal chat loops.

Run the local Hugging Face TinyLlama example:

```powershell
python .\chatModel\LocallyHuggingFaceModel.py
```

The first run may download the model and take time. Local execution also uses
your computer's RAM and disk space.
The `transformers` and `torch` packages required by this example are included
in `requirements.txt`; install them with the setup command above if they are
missing.

Run the Hugging Face hosted API example:

```powershell
python .\chatModel\huggingface.py
```

This requires `HUGGINGFACEHUB_ACCESS_TOKEN` in `.env`.

Run the embedding example:

```powershell
python .\embeddingModel\gemini_Embedding.py
```

This requires `GEMINI_API_KEY` in `.env`.

## Run the Streamlit chatbot

Start the browser application:

```powershell
streamlit run .\chatModel\GoodChatBotUI.py
```

Streamlit usually opens a local address such as:

```text
http://localhost:8501
```

Stop the server with `Ctrl+C`.

## Quick VS Code workflow

1. Open the repository folder in VS Code.
2. Open a terminal with **Terminal > New Terminal**.
3. Activate the environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install or update dependencies:

   ```powershell
   uv pip install -r requirements.txt
   ```

5. Run a file:

   ```powershell
   python .\chatModel\Chatbot.py
   ```

## Simplified setup with uv (no manual activation)

This repository already has a `.venv`. From the repository root, you can install
dependencies and run commands with `uv` without activating the environment:

```powershell
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
uv run --python .\.venv\Scripts\python.exe python .\chatModel\Chatbot.py
```

For normal Python scripts, `uv run python ...` can also use or create an
environment depending on the project setup.

## Windows fallback with standard Python

Use this only if you do not want to use `uv`:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python .\chatModel\Chatbot.py
```

## Common problems

### `uv` is not recognized

Close and reopen the terminal or VS Code, then check:

```powershell
uv --version
```

If needed, reinstall `uv` or use the standard Python fallback.

### Script reports a missing package

Activate the environment and install the requirements again:

```powershell
.\.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
```

The local Hugging Face example requires both `transformers` and `torch`. If
you installed requirements before those packages were added, run the command
above again in the same virtual environment used to run the script.

### Script reports a missing API key

Check that:

- `.env` is in the repository root.
- The variable name matches the provider SDK usage.
- The key value does not contain extra quotation marks.
- The key belongs to an active provider account.

### Streamlit page does not open

Open the address printed in the terminal, usually `http://localhost:8501`.
If the server is already running, stop it with `Ctrl+C` before starting again.

## Daily start checklist

```powershell
cd "C:\Users\ASUS\Desktop\Generative AI"
.\.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
python .\chatModel\Chatbot.py
```

For a browser chatbot, replace the last command with:

```powershell
streamlit run .\chatModel\GoodChatBotUI.py
```
