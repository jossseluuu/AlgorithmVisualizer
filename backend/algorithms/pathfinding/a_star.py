import heapq
from typing import List, Dict, Any, Tuple


def a_star(grid: List[List[int]], start: Tuple[int, int], end: Tuple[int, int]) -> List[Dict[str, Any]]:
    snapshots = []
    rows, cols = len(grid), len(grid[0])
    sr, sc = start
    er, ec = end

    def _heuristic(r, c):
        return abs(r - er) + abs(c - ec)

    g = {(sr, sc): 0}
    f = {(sr, sc): _heuristic(sr, sc)}
    parent = {(sr, sc): None}
    heap = [(f[(sr, sc)], sr, sc)]
    visited = set()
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

    _snapshot(current=(sr, sc), step=f"Starting A* from ({sr},{sc}), h={_heuristic(sr,sc)}")

    found = False
    while heap:
        _, r, c = heapq.heappop(heap)
        if (r, c) in visited:
            continue
        visited.add((r, c))
        visited_list.append(f"{r},{c}")
        frontier_list = [f"{x},{y}" for _, x, y in heap if (x, y) not in visited]

        if (r, c) == (er, ec):
            found = True
            break

        _snapshot(
            current=(r, c),
            step=f"Visiting ({r},{c}), g={g.get((r,c),0)}, h={_heuristic(r,c)}"
        )

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == 0:
                new_g = g[(r, c)] + 1
                if new_g < g.get((nr, nc), float("inf")):
                    g[(nr, nc)] = new_g
                    f_val = new_g + _heuristic(nr, nc)
                    f[(nr, nc)] = f_val
                    parent[(nr, nc)] = (r, c)
                    heapq.heappush(heap, (f_val, nr, nc))
                    frontier_list = [f"{x},{y}" for _, x, y in heap if (x, y) not in visited]
                    _snapshot(
                        current=(r, c),
                        step=f"Updating ({nr},{nc}): g={new_g}, h={_heuristic(nr,nc)}, f={f_val}"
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
            step=f"Optimal path found! Length: {len(path)}"
        )
    else:
        _snapshot(step="No path found.")

    return snapshots
