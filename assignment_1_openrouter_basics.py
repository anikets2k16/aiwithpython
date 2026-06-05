from __future__ import annotations

import os
from typing import Any


OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "openai/gpt-4o-mini"


def resolve_api_key(api_key: str | None = None) -> str:
    """Return an API key from the function argument or environment."""
    if api_key:
        return api_key
    import os
    # Try to read from environment variable
    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        raise ValueError("OpenRouter API key not found. Set OPENROUTER_API_KEY in your environment.")
    return key


from openai import OpenAI

def create_openrouter_client(api_key: str):
    if not api_key:
        raise ValueError("API key is required to create OpenRouter client.")
    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

def build_text_messages(prompt: str, history: list[dict[str, Any]] | None = None) -> list[dict[str, str]]:
    """
    Build the messages list for the chat API.
    History should be a list of dicts like {"role": "user"/"assistant", "content": "..."}.
    """
    messages = []
    if history:
        messages.extend(history)
    # Add the new user prompt at the end
    messages.append({"role": "user", "content": prompt})
    return messages


def ask_text_model(
    prompt: str,
    api_key: str | None = None,
    model: str = DEFAULT_MODEL,
    history: list[dict[str, Any]] | None = None,
) -> str:
    """Send one text-only chat request and return the assistant response."""
    client = create_openrouter_client(resolve_api_key(api_key))

    response = client.chat.completions.create(
        model=model,
        messages=build_text_messages(prompt, history),
        extra_body={"provider": {"data_collection": "deny"}}
    )

    return response.choices[0].message.content if response.choices else ""



if __name__ == "__main__":
    print(ask_text_model("Explain Gradio in one sentence."))
