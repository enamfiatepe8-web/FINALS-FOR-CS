# Rule Responder — Plan

## Approach
- Use Python's `re` module to check messages against regular expressions.
- Keep the pattern-to-reply mapping in a dictionary.
- Normalize or match case-insensitively so capital letters do not prevent a match.
- Check patterns in a predictable order and return the reply for the first match.
- Return a default reply when there is no match.

## Student-written decision and implementation
**STUDENT WRITES:** Decide how the dictionary will represent the patterns and
replies, explain why that structure is suitable, and implement the core matching
function in `src/rule_responder.py`.

The starter code provides the module outline and examples, but the marked
function is intentionally unfinished.
