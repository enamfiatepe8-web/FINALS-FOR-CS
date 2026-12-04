"""Feature 3: keep a conversation transcript and save it to a text file."""


class ChatSession:
    """Store the messages exchanged during one chat session."""

    def __init__(self):
        self.transcript = []

    def add_message(self, speaker, message):
        """Add one speaker/message pair to the transcript."""
        self.transcript.append((speaker, message))

    def get_transcript(self):
        """Return a copy of the transcript so the original is protected."""
        return self.transcript.copy()

    def save_history(self, file_path):
        """Save the transcript in a readable text format."""
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("CS 212 Chat History\\n")
            file.write("====================\\n")
            for speaker, message in self.transcript:
                file.write(f"{speaker}: {message}\\n")
