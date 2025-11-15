"""
Local Chat Client for Ollama

A simple Python CLI tool for chatting with local LLMs via Ollama.
Streams token-by-token responses in real-time, supports custom system prompts,
and allows selection of any locally available Ollama model.

Usage:
    python chat.py [--model MODEL_NAME] [--system "system prompt"]

Example:
    python chat.py --model llama3.1 --system "You are a helpful assistant."
"""

import argparse
import sys
from typing import List, Dict

try:
    import ollama  # type: ignore
except Exception as import_error:  # pragma: no cover
    print("The 'ollama' package is required. Activate your venv and run: pip install -r requirements.txt", file=sys.stderr)
    raise


def run_chat(model: str, system_prompt: str | None) -> None:
    messages: List[Dict[str, str]] = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})

    print(f"Connected to local model: {model}")
    print("Type your message and press Enter. Use '/quit' or '/exit' to stop.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return

        if user_input.lower() in {"/quit", "/exit"}:
            print("Goodbye!")
            return

        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            stream = ollama.chat(model=model, messages=messages, stream=True)
        except Exception as e:
            print(
                "\nError: could not connect to Ollama.\n"
                "- Ensure Ollama is installed and running: & \"$env:ProgramFiles\\Ollama\\ollama.exe\" serve\n"
                "- Ensure the model is pulled: & \"$env:ProgramFiles\\Ollama\\ollama.exe\" pull "
                + model,
                file=sys.stderr,
            )
            raise e

        print("Assistant: ", end="", flush=True)
        assistant_text_parts: List[str] = []
        try:
            for chunk in stream:
                token = chunk.get("message", {}).get("content", "")
                if token:
                    assistant_text_parts.append(token)
                    print(token, end="", flush=True)
        finally:
            print()  # newline after stream

        assistant_text = "".join(assistant_text_parts)
        messages.append({"role": "assistant", "content": assistant_text})


def main() -> None:
    parser = argparse.ArgumentParser(description="Chat with a local Ollama model.")
    parser.add_argument("--model", default="llama3.1", help="Model name to use (default: llama3.1)")
    parser.add_argument(
        "--system",
        default="You are a helpful assistant.",
        help="Optional system prompt to set assistant behavior.",
    )
    args = parser.parse_args()

    try:
        run_chat(model=args.model, system_prompt=args.system)
    except Exception:
        # Already printed a friendly message; exit with non-zero code for clarity
        sys.exit(1)


if __name__ == "__main__":
    main()




