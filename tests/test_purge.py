from memo import parse, compile_purge, compile_report
from memo.ast import validate_purge
from memo.engine import InMemoryDatabase
from typing import cast
from memo.ast import PurgeNode, ReportNode

def test_purge_deletes_rows(db: InMemoryDatabase):
    program = parse("""
    PURGE users {
        where age < 21
    }

    REPORT users {
        pick email, age
    }
    """)

    purge, report = program

    purge = cast(PurgeNode, purge)
    report = cast(ReportNode, report)

    validate_purge(purge)
    compile_purge(purge)(db)

    result = compile_report(report)(db)

    assert result == [
        {"email": "a@test.com", "age": 22},
    ]
