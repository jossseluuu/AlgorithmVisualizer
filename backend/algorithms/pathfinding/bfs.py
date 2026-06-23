from collections import deque
from typing import List, Dict, Any, Tuple


def bfs(grid: List[List[int]], start: Tuple[int, int], end: Tuple[int, int]) -> List[Dict[str, Any]]:
    snapshots = []
    rows, cols = len(grid), len(grid[0])
    sr, sc = start
    er, ec = end

    visited = set()
    frontier = deque([(sr, sc)])
    visited.add((sr, sc))
    parent = {(sr, sc): None}

    visited_list = []
    frontier_list = [f"{sr},{sc}"]

    def _snapshot(current=None, found=False, path=[], step=""):
        snapshots.append({
            "visited":  list(visited_list),
            "frontier": list(frontier_list),
            "path":     list(path),
            "current":  f"{current[0]},{current[1]}" if current else "",
            "found":    found,
            "step":     step,
        })

    _snapshot(current=(sr, sc), step=f"Starting BFS from ({sr},{sc})")

    found = False
    while frontier:
        r, c = frontier.popleft()
        frontier_list = [f"{nr},{nc}" for nr, nc in frontier]

        if (r, c) == (er, ec):
            found = True
            break

        visited_list.append(f"{r},{c}")

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == 0:
                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                frontier.append((nr, nc))
                frontier_list = [f"{x},{y}" for x, y in frontier]

                _snapshot(
                    current=(r, c),
                    step=f"Enqueuing ({nr},{nc}) — queue size: {len(frontier)}"
                )

        _snapshot(
            current=(r, c),
            step=f"Done with ({r},{c}) — visited: {len(visited_list)}, queue: {len(frontier)}"
        )

    path = []
    if found:
        node = (er, ec)
        while node:
            path.append(f"{node[0]},{node[1]}")
            node = parent.get(node)
        path.reverse()
        _snapshot(
            current=(er, ec),
            found=True,
            path=path,
            step=f"Path found! Length: {len(path)}"
        )
    else:
        _snapshot(step="No path found.")

    return snapshots
