import pytest
from memo import parse
from lark.exceptions import UnexpectedToken
from memo.ast import validate_log
from memo import compile_log
from memo.engine import InMemoryDatabase
from typing import cast
from memo.ast import LogNode


def test_log_inserts_row(db: InMemoryDatabase):
    program = parse("""
    LOG users {
        set email = "c@test.com"
        set age = 30
    }
    """)

    log = cast(LogNode, program[0])
    validate_log(log)

    plan = compile_log(log)
    plan(db)

    assert db.tables["users"][-1] == {
        "email": "c@test.com",
        "age": 30
    }

def test_log_requires_values():
    with pytest.raises(UnexpectedToken):
        parse("""
        LOG users {
        }
        """)

