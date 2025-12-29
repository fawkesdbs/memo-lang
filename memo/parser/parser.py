from __future__ import annotations

from pathlib import Path
from typing import cast

from lark import Lark
from memo.parser.transformer import MemoTransformer
from memo.ast import ReportNode, LogNode, ReviseNode, PurgeNode

Program = list[ReportNode | LogNode | ReviseNode | PurgeNode]

GRAMMAR_PATH = Path(__file__).parent.parent / "grammar" / "memo.lark"

grammar = GRAMMAR_PATH.read_text()

# Lark's parse() typing is intentionally loose.
# We isolate that here and cast the result explicitly.
_parser = Lark(
    grammar,
    start="start",
    parser="lalr",
    transformer=MemoTransformer(),
)


def parse(source: str) -> Program:
    tree = _parser.parse(source)  # type: ignore[reportUnknownMemberType]
    return cast(Program, tree)
