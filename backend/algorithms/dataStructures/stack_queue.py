from typing import List, Dict, Any


def _sq_snapshot(items: list, structure: str, highlight: list, state_map: dict, step: str) -> Dict[str, Any]:
    nodes = []
    edges = []
    n = len(items)

    for i, val in enumerate(items):
        if structure == "stack":
            # Stack: bottom-up, latest item on top
            x = 200
            y = 400 - i * 70
        else:
            # Queue: left to right, front on left
            x = 60 + i * 100
            y = 250

        nodes.append({
            "id":    i,
            "value": val,
            "x":     x,
            "y":     y,
            "state": state_map.get(i, "default"),
        })
        if i > 0:
            edges.append({"from": i - 1, "to": i})

    return {
        "nodes":          nodes,
        "edges":          edges,
        "step":           step,
        "highlight_path": highlight,
        "structure":      structure,
    }


def stack_operations(operation: str, value: int = None, stack_data: List[int] = None) -> List[Dict[str, Any]]:
    snapshots = []
    items = list(stack_data) if stack_data else []

    if operation == "push":
        snapshots.append(_sq_snapshot(
            items, "stack", [], {},
            f"Pushing {value} onto stack"
        ))
        items.append(value)
        snapshots.append(_sq_snapshot(
            items, "stack", [len(items) - 1],
            {len(items) - 1: "active"},
            f"Pushed {value} — stack size: {len(items)}"
        ))

    elif operation == "pop":
        if not items:
            snapshots.append(_sq_snapshot(items, "stack", [], {}, "Stack is empty — cannot pop"))
            return snapshots
        top = items[-1]
        snapshots.append(_sq_snapshot(
            items, "stack", [len(items) - 1],
            {len(items) - 1: "deleted"},
            f"Popping {top} from top"
        ))
        items.pop()
        snapshots.append(_sq_snapshot(
            items, "stack", [], {},
            f"Popped {top} — stack size: {len(items)}"
        ))

    elif operation == "peek":
        if not items:
            snapshots.append(_sq_snapshot(items, "stack", [], {}, "Stack is empty"))
            return snapshots
        snapshots.append(_sq_snapshot(
            items, "stack", [len(items) - 1],
            {len(items) - 1: "found"},
            f"Top of stack: {items[-1]}"
        ))

    return snapshots


def queue_operations(operation: str, value: int = None, queue_data: List[int] = None) -> List[Dict[str, Any]]:
    snapshots = []
    items = list(queue_data) if queue_data else []

    if operation == "enqueue":
        snapshots.append(_sq_snapshot(
            items, "queue", [], {},
            f"Enqueuing {value}"
        ))
        items.append(value)
        snapshots.append(_sq_snapshot(
            items, "queue", [len(items) - 1],
            {len(items) - 1: "active"},
            f"Enqueued {value} at rear — queue size: {len(items)}"
        ))

    elif operation == "dequeue":
        if not items:
            snapshots.append(_sq_snapshot(items, "queue", [], {}, "Queue is empty — cannot dequeue"))
            return snapshots
        front = items[0]
        snapshots.append(_sq_snapshot(
            items, "queue", [0],
            {0: "deleted"},
            f"Dequeuing {front} from front"
        ))
        items.pop(0)
        snapshots.append(_sq_snapshot(
            items, "queue", [], {},
            f"Dequeued {front} — queue size: {len(items)}"
        ))

    elif operation == "peek":
        if not items:
            snapshots.append(_sq_snapshot(items, "queue", [], {}, "Queue is empty"))
            return snapshots
        snapshots.append(_sq_snapshot(
            items, "queue", [0],
            {0: "found"},
            f"Front of queue: {items[0]}"
        ))

    return snapshots
