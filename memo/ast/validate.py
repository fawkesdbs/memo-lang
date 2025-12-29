from memo.ast.nodes import ReportNode, LogNode, ReviseNode, PurgeNode


class MemoValidationError(Exception):
    pass


def validate_report(node: ReportNode) -> None:
    if not node.table:
        raise MemoValidationError("REPORT must specify a table name")

    # Rule 1: pick must exist
    if not node.pick:
        raise MemoValidationError(
            "REPORT must include at least one field using 'pick'"
        )

    # Rule 3: no duplicate fields
    if len(set(node.pick)) != len(node.pick):
        raise MemoValidationError(
            "'pick' contains duplicate field names"
        )

    # Rule 4: cap must be > 0
    if node.cap is not None and node.cap <= 0:
        raise MemoValidationError(
            "'cap' must be greater than zero"
        )

def validate_log(node: LogNode) -> None:
    if not node.table:
        raise MemoValidationError("LOG must specify a table name")

    # Rule 1: values must not be empty
    if not node.values:
        raise MemoValidationError(
            "LOG must include at least one field-value pair"
        )
    
def validate_revise(node: ReviseNode) -> None:
    if not node.table:
        raise MemoValidationError("REVISE must specify a table")

    if not node.values:
        raise MemoValidationError("REVISE must include at least one field to update")

def validate_purge(node: PurgeNode) -> None:
    if not node.table:
        raise MemoValidationError("PURGE must specify a table")
