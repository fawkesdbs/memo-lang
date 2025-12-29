from __future__ import annotations

from typing import Any, cast
from lark import Transformer, Token

from memo.ast import (
    ReportNode,
    ConditionNode,
    LogNode,
    ReviseNode,
    PurgeNode,
)
from memo.types import Value


class MemoTransformer(Transformer[Any, Any]):
    # ---------- Program structure ----------

    def start(self, items: list[Any]) -> list[Any]:
        return items

    def statement(self, items: list[Any]) -> Any:
        return items[0]

    # ---------- Terminals ----------

    def IDENT(self, token: Token) -> str:
        return str(token)

    def NUMBER(self, token: Token) -> int:
        return int(token)

    def STRING(self, token: Token) -> str:
        return token[1:-1]

    # ---------- Expressions ----------

    def value(self, items: list[Value]) -> Value:
        return items[0]

    def field_list(self, items: list[str]) -> list[str]:
        return items

    def condition(self, items: list[Any]) -> ConditionNode:
        field, operator, value = items
        return ConditionNode(
            field=field,
            operator=str(operator),
            value=value,
        )

    # ---------- REPORT ----------

    def pick_stmt(self, items: list[Any]) -> tuple[str, list[str]]:
        _, fields = items
        return ("pick", fields)

    def filter_stmt(self, items: list[Any]) -> tuple[str, ConditionNode]:
        _, condition = items
        return ("filter", condition)

    def cap_stmt(self, items: list[Any]) -> tuple[str, int]:
        _, number = items
        return ("cap", number)

    def directive(self, items: list[Any]) -> tuple[str, Any]:
        return items[0]

    def report_stmt(self, items: list[Any]) -> ReportNode:
        table: str | None = None
        directives: list[tuple[str, Any]] = []

        for item in items:
            if isinstance(item, str):
                table = item
            elif isinstance(item, tuple):
                directives.append(item) # type: ignore[arg-type]


        pick: list[str] = []
        filter_: ConditionNode | None = None
        cap: int | None = None

        for name, value in directives:
            if name == "pick":
                pick = value
            elif name == "filter":
                filter_ = value
            elif name == "cap":
                cap = value

        # table is guaranteed by grammar + validation
        return ReportNode(
            table=table or "",
            pick=pick,
            filter=filter_,
            cap=cap,
        )

    # ---------- LOG / REVISE shared ----------

    def assignment(self, items: list[Any]) -> tuple[str, Value]:
        _, field, value = items
        return field, value

    # ---------- LOG ----------

    def log_stmt(self, items: list[Any]) -> LogNode:
        table: str | None = None
        values: dict[str, Value] = {}

        for item in items:
            if isinstance(item, str):
                table = item
            elif isinstance(item, tuple):
                field, value = cast(tuple[str, Value], item)
                values[field] = value

        return LogNode(
            table=table or "",
            values=values,
        )

    # ---------- REVISE / PURGE ----------

    def where_clause(self, items: list[Any]) -> ConditionNode:
        _, condition = items
        return condition

    def revise_stmt(self, items: list[Any]) -> ReviseNode:
        table: str | None = None
        values: dict[str, Value] = {}
        condition: ConditionNode | None = None

        for item in items:
            if isinstance(item, str):
                table = item
            elif isinstance(item, tuple):
                field, value = cast(tuple[str, Value], item)
                values[field] = value
            elif isinstance(item, ConditionNode):
                condition = item

        assert condition is not None

        return ReviseNode(
            table=table or "",
            values=values,
            condition=condition,
        )

    def purge_stmt(self, items: list[Any]) -> PurgeNode:
        table: str | None = None
        condition: ConditionNode | None = None

        for item in items:
            if isinstance(item, str):
                table = item
            elif isinstance(item, ConditionNode):
                condition = item

        assert condition is not None

        return PurgeNode(
            table=table or "",
            condition=condition,
        )
