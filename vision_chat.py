"""Ask questions about an uploaded image using a vision-capable OpenAI model."""

import base64
import mimetypes
import os
from pathlib import Path

VISION_MODEL = os.getenv("OPENAI_VISION_MODEL", "gpt-5.5")
SUPPORTED_VISION_TYPES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}


def image_to_data_url(image_path):
    """Read an image and return a base64 data URL accepted by the Responses API."""
    path = Path(image_path)
    if not path.exists() or not path.is_file():
        raise FileNotFoundError("The uploaded picture could not be found.")

    extension = path.suffix.lower()
    if extension not in SUPPORTED_VISION_TYPES:
        raise ValueError("Image questions support PNG, JPG, JPEG, WEBP, and GIF files.")

    mime_type, _ = mimetypes.guess_type(path.name)
    if mime_type is None:
        raise ValueError("The image file type could not be identified.")

    encoded_image = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded_image}"


def ask_about_image(image_path, question, conversation_history=None, client=None):
    """Send the image and question to a vision model and return its answer.

    conversation_history is a list of (question, answer) pairs from earlier turns
    about the same image. The image is sent again so follow-up questions stay grounded.
    A client can be supplied by tests; otherwise the OpenAI SDK is created here.
    """
    question = question.strip()
    if not question:
        return "Please type a question about the picture."

    api_key = os.getenv("OPENAI_API_KEY")
    if client is None:
        if not api_key:
            raise RuntimeError(
                "The OPENAI_API_KEY is not set. Add your API key as an environment variable "
                "before asking questions about pictures."
            )
        try:
            from openai import OpenAI
        except ImportError as error:
            raise RuntimeError(
                "The OpenAI package is not installed. Run: pip install -r requirements.txt"
            ) from error
        client = OpenAI(api_key=api_key)

    data_url = image_to_data_url(image_path)
    input_messages = []

    for previous_question, previous_answer in conversation_history or []:
        input_messages.append({"role": "user", "content": previous_question})
        input_messages.append({"role": "assistant", "content": previous_answer})

    input_messages.append({
        "role": "user",
        "content": [
            {"type": "input_text", "text": question},
            {"type": "input_image", "image_url": data_url, "detail": "high"},
        ],
    })

    response = client.responses.create(
        model=VISION_MODEL,
        instructions=(
            "You are a helpful image-question assistant. Answer using the visible content "
            "of the supplied image. If text is unclear or something cannot be determined, "
            "say so instead of guessing. Explain educational questions step by step when useful."
        ),
        input=input_messages,
    )
    answer = getattr(response, "output_text", "")
    if not answer:
        raise RuntimeError("The vision model returned an empty answer. Please try again.")
    return answer.strip()
