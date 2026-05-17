from typing import List, Dict, Any, Tuple


def dfs(grid: List[List[int]], start: Tuple[int, int], end: Tuple[int, int]) -> List[Dict[str, Any]]:
    snapshots = []
    rows, cols = len(grid), len(grid[0])
    sr, sc = start
    er, ec = end

    visited = set()
    parent = {(sr, sc): None}
    visited_list = []
    found = False
    path = []

    def _snapshot(current=None, frontier=[], found=False, path=[], step=""):
        snapshots.append({
            "visited":  list(visited_list),
            "frontier": list(frontier),
            "path":     list(path),
            "current":  f"{current[0]},{current[1]}" if current else "",
            "found":    found,
            "step":     step,
        })

    def _dfs(r, c):
        nonlocal found
        if found:
            return

        visited.add((r, c))
        visited_list.append(f"{r},{c}")
        _snapshot(current=(r, c), step=f"Visiting ({r},{c})")

        if (r, c) == (er, ec):
            found = True
            return

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == 0:
                parent[(nr, nc)] = (r, c)
                _dfs(nr, nc)
                if found:
                    return

    _snapshot(current=(sr, sc), step=f"Starting DFS from ({sr},{sc})")
    _dfs(sr, sc)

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
