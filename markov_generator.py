"""Feature 2: Markov text generator using bigram tuple keys."""

import random


def load_words(file_path):
    """Read a training text file and return its words as a list."""
    with open(file_path, "r", encoding="utf-8") as file:
        contents = file.read()
    return contents.split()


def count_words(words):
    """Return a dictionary containing each word and its frequency."""
    word_counts = {}
    for word in words:
        if word not in word_counts:
            word_counts[word] = 0
        word_counts[word] += 1
    return word_counts


def build_successor_map(words):
    """Map each two-word tuple to a list of words that can follow it.

    A list is used because the same two-word sequence may be followed by
    different words in different places in the training text.
    """
    successors = {}

    for index in range(len(words) - 2):
        bigram = (words[index], words[index + 1])

        if bigram not in successors:
            successors[bigram] = []

        successors[bigram].append(words[index + 2])

    return successors


def generate_reply(successors, word_count):
    """Generate up to word_count words, stopping safely at a dead end."""
    if word_count <= 0:
        return ""

    if not successors:
        return "I do not have enough training text to generate a reply."

    current_bigram = random.choice(list(successors.keys()))
    generated_words = [current_bigram[0], current_bigram[1]]

    while len(generated_words) < word_count:
        possible_next_words = successors.get(current_bigram)

        if not possible_next_words:
            break

        next_word = random.choice(possible_next_words)
        generated_words.append(next_word)
        current_bigram = (current_bigram[1], next_word)

    return " ".join(generated_words[:word_count])
