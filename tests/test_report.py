from memo import parse, compile_report
from memo.ast import validate_report
from memo.engine import InMemoryDatabase
from typing import cast
from memo.ast import ReportNode

def test_report_filters_and_picks(db: InMemoryDatabase):
    program = parse("""
    REPORT users {
        pick id, email
        filter age > 20
    }
    """)

    report = cast(ReportNode, program[0])
    validate_report(report)

    plan = compile_report(report)
    result = plan(db)

    assert result == [
        {"id": 1, "email": "a@test.com"}
    ]
