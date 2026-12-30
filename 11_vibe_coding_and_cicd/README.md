# 11. Vibe coding and CI/CD

Work quickly with an AI assistant, and let automated checks protect the result.

## Key ideas

- **Specification**: says what the code must do, including edge cases, before any code exists.
- **Test first**: a person decides the expected values. The assistant writes the code.
- **Review**: read generated code as if a new colleague wrote it.
- **Branch and pull request**: keep unfinished work apart and give others a chance to check it.
- **CI**: runs the tests on a clean machine for every change. **CD** releases what has passed.

## When to use what

| Situation | Use |
|---|---|
| A small, clear function | Assistant with tests |
| Data joins and totals | Assistant with row counts and a hand-worked example |
| Security or payments | Expert review as well |
| Any shared project | Branches and CI |

## Common mistakes

- Accepting code that you cannot explain
- Letting the assistant write both the code and its only tests
- Sending private data or keys to an assistant
- Committing a secret and thinking that deleting it is enough
- A check that has never failed, even on broken code

## Labs

| Lab | You will build |
|---|---|
| [01_ai_assisted_coding](01_ai_assisted_coding.ipynb) | Tests that catch faulty generated code |
| [02_git_and_github_actions](02_git_and_github_actions.ipynb) | A Git history, a conflict and a CI workflow |
