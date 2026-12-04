"""Extra feature: welcome the user by name."""


def greet_user(name):
    """Return a friendly welcome message."""
    cleaned_name = name.strip()

    if cleaned_name:
        return f"Hello, {cleaned_name}! Welcome to the CS 212 Chat App."

    return "Hello! Welcome to the CS 212 Chat App."
