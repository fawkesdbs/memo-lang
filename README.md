# Memo

**Memo** is a small, opinionated, SQL-inspired domain-specific language (DSL) for manipulating tabular data in a controlled, explicit way.
It is implemented end-to-end in Python and demonstrates a complete language pipeline: **grammar → AST → validation → compilation → execution**.

Memo is intentionally **schema-less**, **safe by default**, and designed to prioritize clarity and correctness over convenience.

## Features

Memo v1 supports the following commands:

| Command   | Purpose                 | Status                      |
| --------- | ----------------------- | --------------------------- |
| `LOG`     | Insert rows             | ✅                          |
| `REPORT`  | Query rows              | ✅                          |
| `REVISE`  | Update rows             | ✅                          |
| `PURGE`   | Delete rows             | ✅                          |
| `ONBOARD` | Schema / table creation | ❌ (intentionally deferred) |

Together, these provide a full **CRUD** interface over an in-memory data engine.

## Design Principles

Memo is built around a few explicit principles:

### 1. Clear Separation of Concerns

Each stage of the language has a single responsibility:

- **Grammar** — syntax only
- **Transformer** — AST construction
- **AST** — pure semantic data
- **Validation** — semantic correctness
- **Compiler** — execution planning
- **Engine** — data mutation and querying

No layer leaks into another.

### 2. Safety by Default

Potentially destructive operations require explicit constraints:

- `REVISE` **requires** a `WHERE` clause
- `PURGE` **requires** a `WHERE` clause
- No mass updates or deletes in v1

This prevents accidental data loss.

### 3. No Hidden Behavior

Memo does **not**:

- Auto-generate IDs
- Implicitly create schemas
- Infer defaults

All data mutations are explicit.
Schema management is deferred to a future, schema-aware version.

### Typing Guarantees

Memo is developed under strict static type checking (PyLance / Pyright).
Dynamic boundaries (e.g. Lark parsing) are explicitly isolated and documented.
All public APIs are fully typed.

## Language Overview

### LOG — Insert Data

```memo
LOG users {
    set id = 1
    set email = "a@test.com"
    set age = 22
}
```

- Inserts a new row
- Fields are user-defined
- No automatic IDs or defaults

### REPORT — Query Data

```memo
REPORT users {
    pick email, age
    filter age > 21
    cap 10
}
```

- `pick` selects fields
- `filter` applies a condition
- `cap` limits results
- Queries are read-only

### REVISE — Update Data

```memo
REVISE users {
    set age = 23
    where email = "a@test.com"
}
```

- Updates all matching rows
- `where` is mandatory
- Fields not mentioned remain unchanged
- No error if no rows match

### PURGE — Delete Data

```memo
PURGE users {
    where age < 18
}
```

- Deletes all matching rows
- `where` is mandatory
- Safe, explicit deletion semantics

## Architecture

Memo follows a classic compiler architecture:

![Memo Compiler Architecture](assets/architecture.png)

Execution is deferred until explicitly invoked, allowing:

- Testing
- Inspection
- Future optimization

## Project Structure

```
memo/
├── grammar/
│   └── memo.lark
├── parser/
│   ├── parser.py
│   └── transformer.py
├── ast/
│   ├── nodes.py
│   └── validate.py
├── compiler/
│   └── compile.py
├── engine/
│   └── database.py
tests/
```

Each folder maps cleanly to one architectural layer.

## Testing

Memo uses **pytest** and emphasizes **end-to-end tests**.

Tests cover:

- Individual commands
- Validation failures
- Multi-statement programs
- State mutation correctness

Run tests with:

```bash
pytest
```

All core behavior is test-backed.

## What Memo v1 Does _Not_ Include

These omissions are **intentional**:

- Schemas / table definitions (`ONBOARD`)
- Automatic primary keys
- Persistence (JSON / disk)
- Joins
- Transactions

Memo v1 focuses on **language correctness**, not feature breadth.

## Why This Project Exists

Memo is a learning and design project intended to demonstrate:

- Language design
- Parser construction
- AST modeling
- Compiler pipelines
- Safe mutation semantics
- Test-driven development

It is designed to be readable, extensible, and reviewable.

## Stability & Versioning

Memo follows semantic versioning.

- v1.x: Stable language semantics
- Minor versions may add commands
- Major versions may introduce breaking syntax or engine changes

## Future Work (Optional)

Potential v2 extensions include:

- `ONBOARD` with schema enforcement
- Persistent storage (JSON-backed engine)
- Optional auto-ID generation
- CLI interface
- Query optimizations

None of these are required for Memo v1.

## License

MIT

## Final Note

Memo is intentionally small, explicit, and disciplined.
Every feature present is there by design; every missing feature is missing on purpose.
