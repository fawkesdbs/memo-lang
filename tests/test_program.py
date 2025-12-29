from memo import parse, compile_log, compile_report
from memo.ast import validate_log, validate_report
from memo.engine import InMemoryDatabase
from typing import cast
from memo.ast import LogNode, ReportNode


def test_log_then_report(db: InMemoryDatabase):
    program = parse("""
    LOG users {
        set email = "new@test.com"
        set age = 25
    }

    REPORT users {
        pick email, age
        filter age > 24
    }
    """)

    log_node, report_node = program

    log_node = cast(LogNode, log_node)
    report_node = cast(ReportNode, report_node)

    validate_log(log_node)
    validate_report(report_node)

    compile_log(log_node)(db)
    result = compile_report(report_node)(db)

    assert result == [
        {"email": "new@test.com", "age": 25},
    ]
