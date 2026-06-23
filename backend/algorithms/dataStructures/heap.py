from typing import List, Dict, Any


def _heap_snapshot(arr: list, highlight: list, state_map: dict, step: str, heap_type: str) -> Dict[str, Any]:
    n = len(arr)
    nodes = []
    edges = []
    width = 900

    for i in range(n):
        depth = 0
        tmp = i
        while tmp > 0:
            tmp = (tmp - 1) // 2
            depth += 1
        level_count = 2 ** depth
        level_start = 2 ** depth - 1
        pos_in_level = i - level_start
        x = (width / (level_count + 1)) * (pos_in_level + 1)
        y = depth * 90 + 60
        nodes.append({
            "id":    i,
            "value": arr[i],
            "x":     int(x),
            "y":     y,
            "state": state_map.get(i, "default"),
        })
        if i > 0:
            parent = (i - 1) // 2
            edges.append({"from": parent, "to": i})

    return {
        "nodes":          nodes,
        "edges":          edges,
        "step":           step,
        "highlight_path": highlight,
        "heap_type":      heap_type,
    }


def heap_operations(operation: str, value: int = None, heap_data: List[int] = None, heap_type: str = "min") -> List[Dict[str, Any]]:
    snapshots = []
    arr = list(heap_data) if heap_data else []

    def _compare(a, b):
        return a < b if heap_type == "min" else a > b

    def _sift_up(idx):
        while idx > 0:
            parent = (idx - 1) // 2
            snapshots.append(_heap_snapshot(
                arr, [idx, parent],
                {idx: "active", parent: "comparing"},
                f"Comparing {arr[idx]} with parent {arr[parent]}",
                heap_type
            ))
            if _compare(arr[idx], arr[parent]):
                arr[idx], arr[parent] = arr[parent], arr[idx]
                snapshots.append(_heap_snapshot(
                    arr, [idx, parent],
                    {idx: "active", parent: "active"},
                    f"Swapping {arr[parent]} and {arr[idx]}",
                    heap_type
                ))
                idx = parent
            else:
                break

    def _sift_down(idx, size):
        while True:
            target = idx
            left = 2 * idx + 1
            right = 2 * idx + 2

            if left < size:
                snapshots.append(_heap_snapshot(
                    arr, [target, left],
                    {target: "active", left: "comparing"},
                    f"Comparing {arr[target]} with left child {arr[left]}",
                    heap_type
                ))
                if _compare(arr[left], arr[target]):
                    target = left

            if right < size:
                snapshots.append(_heap_snapshot(
                    arr, [target, right],
                    {target: "active", right: "comparing"},
                    f"Comparing {arr[target]} with right child {arr[right]}",
                    heap_type
                ))
                if _compare(arr[right], arr[target]):
                    target = right

            if target != idx:
                arr[idx], arr[target] = arr[target], arr[idx]
                snapshots.append(_heap_snapshot(
                    arr, [idx, target],
                    {idx: "active", target: "active"},
                    f"Swapping {arr[target]} and {arr[idx]}",
                    heap_type
                ))
                idx = target
            else:
                break

    if operation == "insert":
        arr.append(value)
        snapshots.append(_heap_snapshot(
            arr, [len(arr) - 1],
            {len(arr) - 1: "active"},
            f"Inserted {value} at end",
            heap_type
        ))
        _sift_up(len(arr) - 1)
        snapshots.append(_heap_snapshot(arr, [], {}, f"Heap property restored", heap_type))

    elif operation == "extract":
        if not arr:
            snapshots.append({"nodes": [], "edges": [], "step": "Heap is empty", "highlight_path": [], "heap_type": heap_type})
            return snapshots
        root_val = arr[0]
        arr[0] = arr[-1]
        arr.pop()
        snapshots.append(_heap_snapshot(
            arr, [0],
            {0: "active"},
            f"Extracted {root_val}, moved last element to root",
            heap_type
        ))
        if arr:
            _sift_down(0, len(arr))
        snapshots.append(_heap_snapshot(arr, [], {}, f"Extraction complete", heap_type))

    elif operation == "heapify":
        snapshots.append(_heap_snapshot(arr, [], {}, f"Building heap from array", heap_type))
        n = len(arr)
        for i in range(n // 2 - 1, -1, -1):
            snapshots.append(_heap_snapshot(
                arr, [i],
                {i: "active"},
                f"Heapifying subtree rooted at index {i}",
                heap_type
            ))
            _sift_down(i, n)
        snapshots.append(_heap_snapshot(arr, [], {}, f"Heap built successfully", heap_type))

    return snapshots
