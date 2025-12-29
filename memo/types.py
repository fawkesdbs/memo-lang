from __future__ import annotations

from collections.abc import Callable
from typing import TypeAlias, TYPE_CHECKING

if TYPE_CHECKING:
    from memo.engine.database import InMemoryDatabase


# ---- Core value types ----

Value: TypeAlias = int | str


# ---- Query / mutation primitives ----

Condition: TypeAlias = tuple[str, str, Value]


# ---- Execution model ----
# An execution plan is a compiled, deferred operation
# that mutates or queries a database.
ExecutionPlan: TypeAlias = Callable[["InMemoryDatabase"], object | None]
