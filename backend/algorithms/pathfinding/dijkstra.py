import heapq
from typing import List, Dict, Any, Tuple


def dijkstra(grid: List[List[int]], start: Tuple[int, int], end: Tuple[int, int]) -> List[Dict[str, Any]]:
    snapshots = []
    rows, cols = len(grid), len(grid[0])
    sr, sc = start
    er, ec = end

    dist = {(sr, sc): 0}
    parent = {(sr, sc): None}
    heap = [(0, sr, sc)]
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

    _snapshot(current=(sr, sc), step=f"Starting Dijkstra from ({sr},{sc})")

    found = False
    while heap:
        d, r, c = heapq.heappop(heap)
        if (r, c) in visited:
            continue
        visited.add((r, c))
        visited_list.append(f"{r},{c}")
        frontier_list = [f"{x},{y}" for _, x, y in heap if (x, y) not in visited]

        if (r, c) == (er, ec):
            found = True
            break

        _snapshot(current=(r, c), step=f"Visiting ({r},{c}) with dist {d}")

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == 0:
                new_dist = d + 1
                if new_dist < dist.get((nr, nc), float("inf")):
                    dist[(nr, nc)] = new_dist
                    parent[(nr, nc)] = (r, c)
                    heapq.heappush(heap, (new_dist, nr, nc))
                    frontier_list = [f"{x},{y}" for _, x, y in heap if (x, y) not in visited]
                    _snapshot(
                        current=(r, c),
                        step=f"Relaxing edge to ({nr},{nc}), dist={new_dist}"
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
            step=f"Shortest path found! Length: {len(path)}"
        )
    else:
        _snapshot(step="No path found.")

    return snapshots
