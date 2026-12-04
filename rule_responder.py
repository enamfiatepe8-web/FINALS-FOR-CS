\
"""Feature 1: rule responder using regular expressions and a dictionary."""

import re

# Each dictionary key is a regular-expression pattern; its value is the reply.
RULES = {
    r"\bhello\b": "Hello! How can I help you?",
    r"\bhi\b": "Hi there!",
    r"\bhey\b": "Hey! What would you like to talk about?",
    r"\bmy name is\s+(.+)": "Nice to meet you!",
    r"\bhow are you\b": "I am doing well. How are you?",
    r"\bwhat is your name\b": "I am the CS 212 Chat App.",
    r"\bhelp\b": "You can greet me, tell me your name, or ask how I am.",
    r"\bthank you\b|\bthanks\b": "You are welcome!",
    r"\bbye\b": "Goodbye!",
}

DEFAULT_REPLY = "I am not sure how to respond to that."


def get_rule_reply(message):
    """Return the first matching reply, or DEFAULT_REPLY if no rule matches."""
    for pattern, reply in RULES.items():
        if re.search(pattern, message, re.IGNORECASE):
            return reply
    return DEFAULT_REPLY
