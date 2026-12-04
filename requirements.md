# Markov Text Generator — Requirements

## Purpose
The Markov text generator learns word transitions from a training text and uses
those transitions to produce a new reply.

## Behaviour
1. The generator reads a training text file.
2. It separates the text into words.
3. It builds a successor map using bigrams as tuple keys.
4. Each key represents two consecutive words; its value stores words that have
   followed that pair in the training text.
5. It generates a reply by choosing a possible next word from the successor map.
6. The generated reply contains the requested number of words, where possible.
7. If the training text is too short or does not contain a usable transition,
   the program handles the situation without crashing.

## Example concept
For training words `we like Python and we like coding`, the bigram key
`("we", "like")` can have the successor `["Python", "coding"]`.

The example illustrates the structure; it is not a required fixed training text.
