# Rule Responder — Requirements

## Purpose
The rule responder matches a user's message against known patterns and returns
a prepared reply.

## Behaviour
1. The app accepts a message as text.
2. It checks the message against a collection of regular-expression patterns.
3. The patterns and their replies are stored in a dictionary.
4. Matching is case-insensitive.
5. When a pattern matches, the responder returns the reply associated with it.
6. If no pattern matches, it returns a default response.
7. An empty message must not cause the program to crash.

## Examples
| User input | Expected behaviour |
|---|---|
| `Hello` | Return the greeting reply |
| `HELLO` | Return the same greeting reply (case-insensitive) |
| `My name is Ama` | Return the name-related reply if that pattern is included |
| `Tell me a joke` | Return the default reply if no joke pattern is included |
| empty input | Return the default reply |

The exact wording of replies may be chosen during implementation, but the
behaviour above must be preserved.
