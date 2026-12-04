"""Automated tests for the CS 212 Chat App features."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.rule_responder import get_rule_reply, DEFAULT_REPLY
from src.markov_generator import load_words, count_words, build_successor_map, generate_reply
from src.chat_session import ChatSession
from src.greeter import greet_user
from src.image_upload import save_uploaded_image
from src.vision_chat import image_to_data_url, ask_about_image


class RuleResponderTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(get_rule_reply("Hello"), "Hello! How can I help you?")

    def test_case_insensitive(self):
        self.assertEqual(get_rule_reply("HELLO"), get_rule_reply("Hello"))

    def test_name_pattern(self):
        self.assertEqual(get_rule_reply("My name is Ama"), "Nice to meet you!")

    def test_no_match_and_empty(self):
        self.assertEqual(get_rule_reply("Tell me a joke"), DEFAULT_REPLY)
        self.assertEqual(get_rule_reply(""), DEFAULT_REPLY)

    def test_partial_word_does_not_match(self):
        self.assertEqual(get_rule_reply("shelloworld"), DEFAULT_REPLY)


class MarkovGeneratorTests(unittest.TestCase):
    def test_load_words_and_counts(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "training.txt"
            path.write_text("we like Python we like coding", encoding="utf-8")
            words = load_words(path)
        self.assertEqual(words, ["we", "like", "Python", "we", "like", "coding"])
        self.assertEqual(count_words(words)["we"], 2)

    def test_repeated_bigram_keeps_both_successors(self):
        words = "we like Python we like coding".split()
        successors = build_successor_map(words)
        self.assertEqual(successors[("we", "like")], ["Python", "coding"])

    def test_generate_requested_length_when_transitions_allow(self):
        words = "a b c a b c a b c".split()
        successors = build_successor_map(words)
        with patch("src.markov_generator.random.choice", side_effect=lambda choices: choices[0]):
            reply = generate_reply(successors, 8)
        self.assertEqual(len(reply.split()), 8)

    def test_empty_successor_map_is_safe(self):
        self.assertIn("not have enough", generate_reply({}, 8))

    def test_zero_word_count(self):
        self.assertEqual(generate_reply({}, 0), "")


class ChatSessionTests(unittest.TestCase):
    def test_transcript_and_save(self):
        session = ChatSession()
        session.add_message("You", "Hello")
        session.add_message("Chat app", "Hi there!")
        self.assertEqual(len(session.get_transcript()), 2)

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "history.txt"
            session.save_history(path)
            saved = path.read_text(encoding="utf-8")
        self.assertIn("You: Hello", saved)
        self.assertIn("Chat app: Hi there!", saved)


class GreeterTests(unittest.TestCase):
    def test_personalized_greeting(self):
        self.assertIn("Ama", greet_user("Ama"))

    def test_empty_name(self):
        self.assertIn("Welcome", greet_user("   "))


class ImageUploadTests(unittest.TestCase):
    def test_image_is_copied_to_uploads_folder(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = base / "photo.png"
            source.write_bytes(b"fake image data")
            uploads = base / "uploads"
            saved = save_uploaded_image(source, uploads)
            self.assertTrue(saved.exists())
            self.assertEqual(saved.read_bytes(), b"fake image data")
            self.assertEqual(saved.parent, uploads)

    def test_duplicate_names_get_unique_filenames(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            uploads = base / "uploads"
            first = base / "first.jpg"
            first.write_bytes(b"one")
            save_uploaded_image(first, uploads)
            second = base / "second.jpg"
            second.write_bytes(b"two")
            second.rename(base / "first.jpg")
            saved = save_uploaded_image(base / "first.jpg", uploads)
            self.assertEqual(saved.name, "first_1.jpg")

    def test_non_image_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "notes.txt"
            source.write_text("not an image", encoding="utf-8")
            with self.assertRaises(ValueError):
                save_uploaded_image(source, Path(folder) / "uploads")


class VisionChatTests(unittest.TestCase):
    def test_image_to_data_url_encodes_png(self):
        with tempfile.TemporaryDirectory() as folder:
            image = Path(folder) / "sample.png"
            image.write_bytes(b"sample image bytes")
            data_url = image_to_data_url(image)
        self.assertTrue(data_url.startswith("data:image/png;base64,"))

    def test_image_to_data_url_rejects_unsupported_file(self):
        with tempfile.TemporaryDirectory() as folder:
            image = Path(folder) / "notes.txt"
            image.write_text("not an image", encoding="utf-8")
            with self.assertRaises(ValueError):
                image_to_data_url(image)

    def test_ask_about_image_sends_image_and_question(self):
        class FakeResponse:
            output_text = "The picture shows a bicycle."

        class FakeResponses:
            def __init__(self):
                self.kwargs = None

            def create(self, **kwargs):
                self.kwargs = kwargs
                return FakeResponse()

        class FakeClient:
            def __init__(self):
                self.responses = FakeResponses()

        with tempfile.TemporaryDirectory() as folder:
            image = Path(folder) / "sample.png"
            image.write_bytes(b"sample image bytes")
            fake_client = FakeClient()
            answer = ask_about_image(image, "What is in this picture?", client=fake_client)

        self.assertEqual(answer, "The picture shows a bicycle.")
        content = fake_client.responses.kwargs["input"][0]["content"]
        self.assertEqual(content[0]["text"], "What is in this picture?")
        self.assertEqual(content[1]["type"], "input_image")

    def test_follow_up_question_includes_previous_conversation(self):
        class FakeResponse:
            output_text = "It has two wheels."

        class FakeResponses:
            def create(self, **kwargs):
                self.kwargs = kwargs
                return FakeResponse()

        class FakeClient:
            def __init__(self):
                self.responses = FakeResponses()

        with tempfile.TemporaryDirectory() as folder:
            image = Path(folder) / "sample.jpg"
            image.write_bytes(b"sample image bytes")
            fake_client = FakeClient()
            history = [("What is it?", "It is a bicycle.")]
            answer = ask_about_image(image, "How many wheels?", history, client=fake_client)

        self.assertEqual(answer, "It has two wheels.")
        messages = fake_client.responses.kwargs["input"]
        self.assertEqual(messages[0]["content"], "What is it?")
        self.assertEqual(messages[1]["content"], "It is a bicycle.")
        self.assertEqual(messages[2]["content"][0]["text"], "How many wheels?")


if __name__ == "__main__":
    unittest.main()
