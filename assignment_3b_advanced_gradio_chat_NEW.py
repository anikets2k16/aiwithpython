from __future__ import annotations

import os
from typing import Any

import gradio as gr
from openai import OpenAI

from assignment_2_multimodal_messages import build_multimodal_messages

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "openai/gpt-4o-mini"
APP_TITLE = "Advanced Multimodal Chat"


def stream_advanced_chat(
    message: dict[str, Any],
    history: list[dict[str, Any]],
    api_key: str,
    temperature: float,
    max_tokens: int,
):
    """Stream a multimodal response into Gradio with advanced controls."""
    api_key = (api_key or os.getenv("OPENROUTER_API_KEY") or "").strip()
    if not api_key:
        yield "Add your OpenRouter API key first."
        return

    client = OpenAI(base_url=OPENROUTER_BASE_URL, api_key=api_key)

    response = client.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=build_multimodal_messages(history, message),
        stream=True,
        temperature=temperature,
        max_tokens=max_tokens,
        extra_body={"provider": {"data_collection": "deny"}}
    )

    answer = ""
    for chunk in response:
        delta = chunk.choices[0].delta.content
        if delta:
            answer += delta
            yield answer


def build_demo() -> gr.ChatInterface:
    """Create the advanced Gradio app with extra controls."""
    return gr.ChatInterface(
        fn=stream_advanced_chat,
        type="messages",
        multimodal=True,
        title=APP_TITLE,
        textbox=gr.MultimodalTextbox(file_types=["image"]),
        additional_inputs=[
            gr.Textbox(label="OpenRouter API Key", type="password"),
            gr.Slider(label="Temperature", minimum=0.0, maximum=1.0, value=0.7, step=0.1),
            gr.Slider(label="Max Tokens", minimum=64, maximum=2048, value=512, step=64),
        ],
    )


demo = build_demo()

if __name__ == "__main__":
    demo.launch()
