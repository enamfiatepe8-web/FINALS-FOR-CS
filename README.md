# CS 212 Chat App — Completed Features

This project implements the two required starter features, the third feature in
the project roadmap, and one extra feature.

## Features

1. **Rule responder** — uses a dictionary of regular-expression patterns and
   prepared replies. Matching is case-insensitive.
2. **Markov text generator** — reads `data/training.txt`, counts word frequency,
   builds a successor dictionary with two-word tuple keys, and generates replies.
3. **Conversation memory and saved history** — the `ChatSession` class keeps a
   transcript and saves it to `chat_history/latest_chat.txt` when the user quits.
4. **Extra: personalized greeter** — asks for the user's name and displays a
   personalized welcome.

## Project structure

- `main.py` — launcher
- `src/rule_responder.py` — Feature 1
- `src/markov_generator.py` — Feature 2
- `src/chat_session.py` — Feature 3
- `src/greeter.py` — personalized greeter
- `src/image_upload.py` — picture selection and upload
- `src/vision_chat.py` — sends the uploaded picture and user questions to a vision model
- `data/training.txt` — Markov training text
- `specs/` — original project requirements, plans, and validation guides
- `tests/test_chat_app.py` — automated tests

## Install and configure

Install the required package:

```bash
pip install -r requirements.txt
```

Set `OPENAI_API_KEY` as an environment variable before running the app. Keep this key private; do not put it in source code or commit it to a repository. API usage may incur charges. If you are under 18, ask a parent or guardian to manage any API account, key, and billing.

On Windows PowerShell, for the current terminal session, you can set it with:

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

## Run

From the main project folder:

```bash
python main.py
```

## Run the tests

```bash
python -m unittest discover -s tests
```

## Data-structure decisions

- `RULES` is a dictionary because each regular-expression pattern maps directly
  to its reply. The insertion order gives predictable first-match behaviour.
- The training words are stored in a list because their order matters.
- `count_words()` returns a dictionary mapping each word to its frequency.
- The Markov successor map is a dictionary. Each key is a two-word tuple, and
  each value is a list of possible next words. A list is necessary because one
  bigram may be followed by different words in different parts of the text.
- `ChatSession.transcript` is a list of speaker/message tuples because messages
  must remain in conversation order and may repeat.

## Important behaviour

- Empty messages do not crash the app.
- The rule responder uses a default reply when no pattern matches.
- If no Markov transitions are available, the generator returns a clear message.
- Generated Markov text is based on the training text and is not guaranteed
  factual information.
- The transcript is saved after the user types `quit`.

## Upload a picture and ask questions

1. Start the app with `python main.py`.
2. Type `/image` and choose a PNG, JPG, JPEG, WEBP, or GIF picture.
3. After the upload confirmation, type a question about the picture.
4. Ask follow-up questions about the same picture; the app keeps the image active during the session.
5. Type `/clearimage` to stop using that picture and return to ordinary chatbot replies.

The image is copied into the project's `uploads/` folder. For each image question, the app sends the picture and question to the OpenAI Responses API using a vision-capable model (default: `gpt-5.5`; change it with the `OPENAI_VISION_MODEL` environment variable if your API account uses another supported model). The model can describe visible content, read legible text, and answer questions, but it can make mistakes; unclear details should be checked. The image is transmitted to the OpenAI API for analysis, so do not upload private or sensitive pictures. Image input and model usage may incur API charges.

The app needs an internet connection and a valid `OPENAI_API_KEY` environment variable for image questions. Without the key, the normal rule responder and Markov chatbot still work, but image questions will show a setup message. Never share the API key or save it in the project files.
