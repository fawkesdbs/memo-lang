from memo import parse, compile_report, compile_revise
from memo.ast import validate_revise
from memo.engine import InMemoryDatabase
from typing import cast
from memo.ast import ReportNode, ReviseNode

def test_revise_updates_rows(db: InMemoryDatabase):
    program = parse("""
    REVISE users {
        set age = 23
        where email = "a@test.com"
    }

    REPORT users {
        pick email, age
        filter email = "a@test.com"
    }
    """)

    revise, report = program

    revise = cast(ReviseNode, revise)
    report = cast(ReportNode, report)

    validate_revise(revise)
    compile_revise(revise)(db)

    result = compile_report(report)(db)

    assert result == [{"email": "a@test.com", "age": 23}]
