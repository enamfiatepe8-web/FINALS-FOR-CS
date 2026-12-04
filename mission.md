# Mission

The purpose of this project is to build a Python chat app that can respond to a
user's messages.

The app will provide two kinds of responses:
- A rule responder that matches user messages against patterns and returns a
  prepared reply.
- A Markov text generator that learns word-to-word patterns from a training text
  and generates a new reply.

The app is intended for a user who wants to interact with a simple text-based
chat program.

The app must:
- accept messages from the user;
- provide a response using the implemented response features;
- handle empty or unrecognized input without crashing; and
- keep its behaviour understandable and testable.

The app must never present generated text as guaranteed factual information.
