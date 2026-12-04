"""Run the CS 212 chat app with rules, Markov replies, saved history, and image Q&A."""

from pathlib import Path

from rule_responder import DEFAULT_REPLY, get_rule_reply
from markov_generator import load_words, count_words, build_successor_map, generate_reply
from chat_session import ChatSession
from greeter import greet_user
from image_upload import select_image_file, save_uploaded_image
from vision_chat import ask_about_image

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
TRAINING_FILE = PROJECT_FOLDER / "data" / "training.txt"
HISTORY_FOLDER = PROJECT_FOLDER / "chat_history"
UPLOADS_FOLDER = PROJECT_FOLDER / "uploads"
MARKOV_WORD_COUNT = 20


def main():
    print("CS 212 Chat App")
    name = input("What is your name? ").strip()
    welcome = greet_user(name)
    print(welcome)

    session = ChatSession()
    session.add_message("Chat app", welcome)

    try:
        words = load_words(TRAINING_FILE)
        word_counts = count_words(words)
        successors = build_successor_map(words)
        print(f"Chat app: I have learned from {sum(word_counts.values())} words.")
    except FileNotFoundError:
        successors = {}
        print("Chat app: I could not find data/training.txt.")

    active_image = None
    image_conversation = []
    print("Type '/image' to upload a picture, '/clearimage' to stop asking about it, or 'quit' to exit.")

    while True:
        message = input("You: ").strip()

        if message.lower() == "/image":
            image_path = select_image_file()
            if image_path is None:
                reply = "No picture was selected."
            else:
                try:
                    saved_path = save_uploaded_image(image_path, UPLOADS_FOLDER)
                    active_image = saved_path
                    image_conversation = []
                    relative_path = saved_path.relative_to(PROJECT_FOLDER)
                    session.add_message("You", f"Uploaded picture: {relative_path}")
                    reply = (
                        f"Picture uploaded: {relative_path}. You can now ask me questions "
                        "about what is in the picture."
                    )
                except (FileNotFoundError, ValueError, OSError) as error:
                    reply = f"I could not upload that picture: {error}"
            print("Chat app:", reply)
            session.add_message("Chat app", reply)
            continue

        if message.lower() == "/clearimage":
            active_image = None
            image_conversation = []
            reply = "The active picture has been cleared. You can still chat normally."
            print("Chat app:", reply)
            session.add_message("You", message)
            session.add_message("Chat app", reply)
            continue

        if message.lower() == "quit":
            session.add_message("You", message)
            goodbye = "Goodbye!"
            print("Chat app:", goodbye)
            session.add_message("Chat app", goodbye)
            break

        session.add_message("You", message)

        if not message:
            reply = "Please type a message."
        elif active_image is not None:
            try:
                reply = ask_about_image(active_image, message, image_conversation)
                image_conversation.append((message, reply))
            except (RuntimeError, ValueError, FileNotFoundError, OSError) as error:
                reply = f"I could not answer the picture question: {error}"
        else:
            rule_reply = get_rule_reply(message)
            if rule_reply != DEFAULT_REPLY:
                reply = rule_reply
            else:
                reply = generate_reply(successors, MARKOV_WORD_COUNT)

        print("Chat app:", reply)
        session.add_message("Chat app", reply)

    HISTORY_FOLDER.mkdir(exist_ok=True)
    history_file = HISTORY_FOLDER / "latest_chat.txt"
    session.save_history(history_file)
    print(f"Chat app: Conversation saved to {history_file.relative_to(PROJECT_FOLDER)}.")


if __name__ == "__main__":
    main()
