## Local Chat with Ollama (Windows)

A simple Python CLI tool for chatting with local LLMs via [Ollama](https://ollama.com/) on Windows. Streams token-by-token responses in real-time, supports custom system prompts, and allows selection of any locally available Ollama model (default: `llama3.1`).

### Features
- Streamed responses for a responsive chat feel
- Choose any locally available Ollama model with `--model`
- Optional system prompt via `--system`
- Windows-first instructions using PowerShell

### Requirements
- Windows 10/11
- PowerShell
- Python 3.9+
- Internet access (first-time model download)

---

### Quick Start (Recommended)
1) Install Ollama (choose one):
   - Winget:
     ```powershell
     winget install -e --id Ollama.Ollama
     ```
   - Or download the Windows installer from: `https://ollama.com/download/windows`

2) Start the Ollama server (keep it running in a terminal):
   ```powershell
   & "$env:ProgramFiles\Ollama\ollama.exe" serve
   ```

3) In a new PowerShell window, pull a model (example: Llama 3.1):
   ```powershell
   & "$env:ProgramFiles\Ollama\ollama.exe" pull llama3.1
   ```

4) Create a Python virtual environment and install dependencies:
   ```powershell
   cd "C:\Users\Enduser\Documents\openaigpt"
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

5) Run the chat client:
   ```powershell
   python .\chat.py --model llama3.1
   ```

Type your message and press Enter. Use `/quit` or `/exit` to stop.

---

### Usage
```powershell
python .\chat.py [--model MODEL_NAME] [--system "system prompt text"]
```

- **--model**: Name of the local model to use (default: `llama3.1`). Examples: `mistral`, `llama3.2:3b`, `qwen2` (must be pulled first).
- **--system**: Optional system prompt to set assistant behavior.

Examples:
```powershell
# Default model
python .\chat.py

# Use Mistral
python .\chat.py --model mistral

# Custom system prompt
python .\chat.py --system "You are a terse assistant. Reply briefly."
```

List locally available models:
```powershell
& "$env:ProgramFiles\Ollama\ollama.exe" list
```

Pull another model (example):
```powershell
& "$env:ProgramFiles\Ollama\ollama.exe" pull mistral
```

---

### How It Works
- `chat.py` uses the `ollama` Python package to call the local Ollama server and stream chat responses.
- Messages are kept in memory for the current session.
- Exiting the program clears the in-memory history.

---

### Updating
- Update Python deps (inside the venv):
  ```powershell
  pip install -U -r requirements.txt
  ```
- Update Ollama itself via Apps & Features or:
  ```powershell
  winget upgrade -e --id Ollama.Ollama
  ```

---

### Troubleshooting
- **Cannot connect / connection refused**:
  - Ensure the server is running: `& "$env:ProgramFiles\Ollama\ollama.exe" serve`
  - If you close the serve window, start it again before running `chat.py`.

- **Model not found**:
  - Pull the model first: `& "$env:ProgramFiles\Ollama\ollama.exe" pull <model>`
  - Verify installed models: `& "$env:ProgramFiles\Ollama\ollama.exe" list`

- **PowerShell execution policy blocks venv activation**:
  - Use one of:
    ```powershell
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    .\.venv\Scripts\Activate.ps1
    ```
    or call the Python interpreter directly without activating the venv:
    ```powershell
    .\.venv\Scripts\python.exe .\chat.py --model llama3.1
    ```

- **Python cannot import `ollama`**:
  - Activate the venv and reinstall: `pip install -r requirements.txt`

- **Slow or large downloads**:
  - Models can be several GB. Ensure sufficient disk space and a stable connection.

---

### Uninstall / Cleanup
- Remove the virtual environment: delete the `.venv` folder.
- Remove downloaded models (optional):
  ```powershell
  & "$env:ProgramFiles\Ollama\ollama.exe" rm <model>
  ```
- Uninstall Ollama:
  ```powershell
  winget uninstall -e --id Ollama.Ollama
  ```

---

### FAQ
- **Where are models stored?**
  - Ollama stores models under your user profile (varies by version). Use `ollama list` to see what is installed.

- **Can I use this on WSL or Linux/macOS?**
  - The script is cross-platform, but this README focuses on Windows. On other OSes, install Ollama and Python similarly and run `python chat.py`.

- **How do I change the default model?**
  - Pass `--model <name>` when running, or change the default in `chat.py`.

---

### Project Structure
- `chat.py`: Terminal chat client using the local Ollama server
- `requirements.txt`: Python dependencies

---

### License
MIT (or your preferred license). Replace this line with your actual license if different.
