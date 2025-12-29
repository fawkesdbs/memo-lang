from memo.ast import ReportNode, LogNode, ReviseNode, PurgeNode
from memo.engine import InMemoryDatabase
from memo.types import ExecutionPlan


def compile_report(node: ReportNode) -> ExecutionPlan:
    """
    Compile a ReportNode into an executable function.
    The returned function accepts a database object.
    """

    table = node.table
    pick = node.pick
    cap = node.cap

    if node.filter:
        condition = (
            node.filter.field,
            node.filter.operator,
            node.filter.value,
        )
    else:
        condition = None

    def execution_plan(db: InMemoryDatabase):
        return db.report(
            table=table,
            pick=pick,
            filter=condition,
            cap=cap,
        )

    return execution_plan

def compile_log(node: LogNode) -> ExecutionPlan:
    """
    Compile a LogNode into an executable function.
    The returned function accepts a database object.
    """

    table = node.table
    values = node.values

    def execution_plan(db: InMemoryDatabase):
        return db.insert(
            table=table,
            values=values,
        )

    return execution_plan

def compile_revise(node: ReviseNode) -> ExecutionPlan:
    """
    Compile a ReviseNode into an executable function.
    The returned function accepts a database object.
    """

    table = node.table
    values = node.values
    condition = (
        node.condition.field,
        node.condition.operator,
        node.condition.value,
    )

    def execution_plan(db: InMemoryDatabase):
        return db.update(
            table=table,
            values=values,
            condition=condition,
        )

    return execution_plan

def compile_purge(node: PurgeNode) -> ExecutionPlan:
    table = node.table
    condition = (
        node.condition.field,
        node.condition.operator,
        node.condition.value,
    )

    def execution_plan(db: InMemoryDatabase):
        return db.delete(
            table=table,
            condition=condition,
        )

    return execution_plan