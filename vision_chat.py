
"""Ask questions about uploaded images using an OpenAI vision model."""

import base64
import mimetypes
import os
from pathlib import Path

VISION_MODEL = os.getenv("OPENAI_VISION_MODEL", "gpt-5.5")

SUPPORTED_VISION_TYPES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
}


def image_to_data_url(image_path):
    """Convert an image file into a base64 data URL."""

    path = Path(image_path)

    if not path.exists():
        raise FileNotFoundError(
            "The uploaded image could not be found."
        )

    if not path.is_file():
        raise ValueError(
            "The specified image path is not a file."
        )

    extension = path.suffix.lower()

    if extension not in SUPPORTED_VISION_TYPES:
        raise ValueError(
            "Unsupported image format. Use PNG, JPG, JPEG, WEBP, or GIF."
        )

    mime_type, _ = mimetypes.guess_type(path.name)

    if not mime_type or not mime_type.startswith("image/"):
        raise ValueError(
            "The image file type could not be identified."
        )

    try:
        image_bytes = path.read_bytes()
    except OSError as error:
        raise RuntimeError(
            "Unable to read the uploaded image."
        ) from error

    if not image_bytes:
        raise ValueError("The uploaded image is empty.")

    encoded_image = base64.b64encode(image_bytes).decode("utf-8")

    return f"data:{mime_type};base64,{encoded_image}"


def validate_conversation_history(conversation_history):
    """Validate previous question-and-answer pairs."""

    if conversation_history is None:
        return []

    if not isinstance(conversation_history, (list, tuple)):
        raise ValueError(
            "Conversation history must be a list of question-and-answer pairs."
        )

    validated_history = []

    for item in conversation_history:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            raise ValueError(
                "Each conversation history entry must contain a question and an answer."
            )

        previous_question, previous_answer = item

        if not isinstance(previous_question, str) or not isinstance(previous_answer, str):
            raise ValueError(
                "Previous questions and answers must be text."
            )

        if previous_question.strip() and previous_answer.strip():
            validated_history.append(
                (previous_question.strip(), previous_answer.strip())
            )

    return validated_history


def ask_about_image(
    image_path,
    question,
    conversation_history=None,
    client=None,
):
    """Ask an OpenAI vision model a question about an uploaded image.

    Args:
        image_path: Path to the uploaded image.
        question: User's question about the image.
        conversation_history: Previous (question, answer) pairs.
        client: Optional OpenAI client, useful for testing.

    Returns:
        A string containing the model's answer.

    Raises:
        ValueError: If the question or input is invalid.
        FileNotFoundError: If the image does not exist.
        RuntimeError: If the API cannot be initialized or called.
    """

    # Validate the question.
    if not isinstance(question, str):
        raise ValueError("Your question must be text.")

    question = question.strip()

    if not question:
        return "Please type a question about the picture."

    # Validate conversation history.
    history = validate_conversation_history(conversation_history)

    # Initialize the OpenAI client if one was not supplied.
    if client is None:
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is missing. "
                "Set your API key as an environment variable."
            )

        try:
            from openai import OpenAI

            client = OpenAI(api_key=api_key)

        except ImportError as error:
            raise RuntimeError(
                "The OpenAI package is not installed. "
                "Run: pip install -r requirements.txt"
            ) from error

        except Exception as error:
            raise RuntimeError(
                "Unable to initialize the OpenAI client."
            ) from error

    # Convert the uploaded image.
    data_url = image_to_data_url(image_path)

    # Build the conversation messages.
    input_messages = []

    for previous_question, previous_answer in history:
        input_messages.append({
            "role": "user",
            "content": previous_question,
        })

        input_messages.append({
            "role": "assistant",
            "content": previous_answer,
        })

    # Add the current question and image.
    input_messages.append({
        "role": "user",
        "content": [
            {
                "type": "input_text",
                "text": question,
            },
            {
                "type": "input_image",
                "image_url": data_url,
                "detail": "high",
            },
        ],
    })

    # Send the request to the OpenAI Responses API.
    try:
        response = client.responses.create(
            model=VISION_MODEL,
            instructions=(
                "You are a helpful image-question assistant. "
                "Answer questions using the visible content of the supplied image. "
                "Do not invent details or make unsupported assumptions. "
                "If something is unclear or cannot be determined, "
                "explain that clearly. "
                "For educational questions, provide clear, "
                "well-organized explanations when appropriate."
            ),
            input=input_messages,
        )

    except Exception as error:
        raise RuntimeError(
            f"Unable to process the image question: {error}"
        ) from error

    # Extract the model's response.
    answer = getattr(response, "output_text", None)

    if not isinstance(answer, str) or not answer.strip():
        raise RuntimeError(
            "The vision model returned an empty response. Please try again."
        )

    return answer.strip()

