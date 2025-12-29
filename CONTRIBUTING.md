# Contributing to Memo

Thank you for your interest in contributing.

## Scope

Memo prioritizes:

- Explicit semantics
- Clear compiler boundaries
- Strict typing
- Minimal feature surface

New features should be discussed before implementation.

## Development Guidelines

- Python >= 3.11
- Static typing is enforced (PyLance / Pyright strict mode)
- Tests are required for semantic changes
- Do not introduce implicit behavior

## Commenting Guidelines

- Do not comment obvious code
- Comment intent, invariants, or non-obvious constraints
- Dynamic boundaries must include a brief justification comment
- Public functions should have docstrings; internal helpers should not

## Running Tests

```bash
pytest
```

## Style

- Prefer clarity over cleverness
- Avoid premature abstraction
- Keep layers separated (grammar → AST → validation → compiler → engine)
