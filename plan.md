# Markov Text Generator — Plan

## Approach
- Read a plain-text training file.
- Split the text into a sequence of words.
- Build a dictionary whose keys are two-word tuples (bigrams).
- Store the possible following words for each key.
- Choose a starting bigram and repeatedly select a successor to build a reply.
- Stop when the requested word count is reached or no successor is available.

## Student-written decision and implementation
**STUDENT WRITES:** Decide and explain the data structures used for the word
sequence and successor map. The course README specifically requires bigrams to
be stored as tuple keys. Implement the file-reading, counting/building, and
generation functions in `src/markov_generator.py`.

The starter code contains function headings and TODO comments, not completed
implementations. Be prepared to explain each line in your viva.
