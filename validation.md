# Markov Text Generator — Validation

Use `data/training.txt` or create a small training text of your own.

| Test | Setup | Expected result |
|---|---|---|
| Training data loads | Read `data/training.txt` | A non-empty sequence of words |
| Bigram key | Training text contains `we like Python` | Key `("we", "like")` has `Python` as a successor |
| Repeated bigram | Text contains `we like Python ... we like coding` | Key `("we", "like")` has both successors |
| Requested length | Generate 8 words from valid training data | Output has 8 words, if transitions permit |
| Missing/empty file | Use an empty training file | Clear, safe handling; no crash |
| Dead end | Choose a bigram with no successor | Generation stops safely or reports that it cannot continue |

Record the training text, requested word count, and actual output for at least
two tests. Markov output can vary because successor choices may be random.
