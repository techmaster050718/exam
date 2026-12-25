# Python Revision

## Fundamentals
**Definition:** Python is a dynamically typed, interpreted language with strong runtime object behavior.
**Variables:** Names refer to objects; assignment is rebinding, not copying by default.
**Mutability:** Lists, dictionaries and sets are mutable. Tuples and strings are immutable sequences.
**Functions:** `def` defines functions. Arguments may be positional, keyword, defaulted or variable-length.

```python
def add(a: int, b: int = 0) -> int:
    return a + b
```

## Control Flow and Exceptions
Use `if/elif/else`, `for`, `while`, `break`, `continue`, and `try/except/else/finally`. The `finally` block is intended for cleanup and normally executes on normal and exceptional exits.

## OOP
Classes define state and behavior. `self` refers to the current instance. `@staticmethod` defines a method not bound to class or instance; `@classmethod` receives the class; `@property` exposes computed attributes.

## Iterables and Generators
A list comprehension creates a complete list. A generator expression yields values lazily. A function containing `yield` is a generator and preserves execution state between yields.

| Structure | Ordered | Mutable | Duplicate keys/values |
|---|---|---|---|
| list | Yes | Yes | Values may repeat |
| tuple | Yes | No | Values may repeat |
| set | No | Yes | Unique values |
| dict | Insertion-preserved | Yes | Unique keys |

## Python Runtime
CPython's GIL allows only one thread to execute Python bytecode at a time. Use processes or native I/O solutions for CPU parallelism; use async or threads appropriately for I/O waiting.

**Backend concepts:** Pydantic validates typed data. FastAPI's `Depends` resolves dependencies. SQLAlchemy manages SQL and ORM sessions. Alembic versions database schema migrations.

## Short Revision
- `==` invokes value equality; `is` checks identity.
- Mutable defaults should not be used as function state.
- Generators stream data with low memory.
- Exceptions should not be used for ordinary control flow.
- Async code must avoid blocking calls on the event loop.
