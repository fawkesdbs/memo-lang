from __future__ import annotations

from typing import Dict, List
from memo.types import Condition, Value


class InMemoryDatabase:
    def __init__(self, tables: Dict[str, List[Dict[str, Value]]]):
        self.tables = tables

    def report(
        self,
        table: str,
        pick: List[str],
        filter: Condition | None = None,
        cap: int | None = None,
    ) -> List[Dict[str, Value]]:
        if table not in self.tables:
            raise ValueError(f"Table '{table}' does not exist")

        rows = list(self.tables[table])

        # 1. FILTER
        if filter is not None:
            field, op, value = filter
            rows = [row for row in rows if self._matches(row, field, op, value)]

        # 2. PICK
        rows = [
            {field: row[field] for field in pick if field in row}
            for row in rows
        ]

        # 3. CAP
        if cap is not None:
            rows = rows[:cap]

        return rows

    def insert(self, table: str, values: Dict[str, Value]) -> None:
        self.tables.setdefault(table, []).append(dict(values))

    def update(
        self,
        table: str,
        values: Dict[str, Value],
        condition: Condition,
    ) -> int:
        if table not in self.tables:
            return 0

        field, op, value = condition
        updated = 0

        for row in self.tables[table]:
            if self._matches(row, field, op, value):
                row.update(values)
                updated += 1

        return updated

    def delete(self, table: str, condition: Condition) -> int:
        if table not in self.tables:
            return 0

        field, op, value = condition
        rows = self.tables[table]

        original_len = len(rows)

        self.tables[table] = [
            row for row in rows
            if not self._matches(row, field, op, value)
        ]

        return original_len - len(self.tables[table])

    def _matches(
        self,
        row: Dict[str, Value],
        field: str,
        op: str,
        value: Value,
    ) -> bool:
        if field not in row:
            return False

        left = row[field]

        if op == "=":
            return left == value
        
        if not isinstance(left, int) or not isinstance(value, int):
            return False

        if op == ">":
            return left > value
        if op == "<":
            return left < value
        if op == ">=":
            return left >= value
        if op == "<=":
            return left <= value

        raise ValueError(f"Unsupported operator '{op}'")
