# Roadmap

Build the chat app in this order:

1. **Rule responder**
   - Match user input against regular-expression patterns.
   - Store patterns and their replies in a dictionary.
   - Return an appropriate reply when a pattern matches.

2. **Markov text generator**
   - Read a training text.
   - Count words and build a successor map.
   - Store bigrams as tuple keys.
   - Generate a reply containing a specified number of words.

3. **Conversation memory and saved history**
   - Add a `ChatSession` class.
   - Keep a conversation transcript.
   - Save the transcript to a file.

The first two features are the scope of this starter package. Feature 3 is listed
because it appears in the course project roadmap; it is not implemented here.
