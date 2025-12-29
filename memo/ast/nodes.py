from dataclasses import dataclass
from typing import List, Optional, Union, Any

@dataclass(frozen=True)
class ConditionNode:
    field: str
    operator: str
    value: Union[int, str]


@dataclass(frozen=True)
class ReportNode:
    table: str
    pick: List[str]
    filter: Optional[ConditionNode] = None
    cap: Optional[int] = None

@dataclass(frozen=True)
class LogNode:
    table: str
    values: dict[str, Any]

@dataclass(frozen=True)
class ReviseNode:
    table: str
    values: dict[str, Any]
    condition: ConditionNode

@dataclass(frozen=True)
class PurgeNode:
    table: str
    condition: ConditionNode