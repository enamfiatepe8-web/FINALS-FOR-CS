# Rule Responder — Validation

Run the responder tests after implementing the TODO.

| Test | Input | Expected result |
|---|---|---|
| Greeting | `Hello` | Greeting reply |
| Case-insensitive greeting | `HELLO` | Same greeting reply |
| Name pattern | `My name is Ama` | Name-related reply |
| No match | `Tell me a joke` | Default reply |
| Empty input | empty string | Default reply |
| Partial word | `shelloworld` | Must not match `hello` unless the pattern intentionally allows it |

Also test at least one input of your own and record the input and actual output.
