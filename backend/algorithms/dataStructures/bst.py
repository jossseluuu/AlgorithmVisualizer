from typing import List, Dict, Any, Optional


class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.id = id(self)


def compute_layout(node, depth=0, counter=None):
    if counter is None:
        counter = [0]
    if not node:
        return {}
    coords = {}
    coords.update(compute_layout(node.left, depth + 1, counter))
    coords[node.id] = {"x": counter[0] * 80 + 60, "y": depth * 90 + 60}
    counter[0] += 1
    coords.update(compute_layout(node.right, depth + 1, counter))
    return coords


def tree_to_snapshot(root, highlight_ids=None, state_map=None, step=""):
    if highlight_ids is None:
        highlight_ids = []
    if state_map is None:
        state_map = {}
    if not root:
        return {"nodes": [], "edges": [], "step": step, "highlight_path": []}

    coords = compute_layout(root, counter=[0])
    nodes, edges = [], []

    def traverse(node):
        if not node:
            return
        pos = coords.get(node.id, {"x": 0, "y": 0})
        nodes.append({
            "id":    node.id,
            "value": node.value,
            "x":     pos["x"],
            "y":     pos["y"],
            "state": state_map.get(node.id, "default"),
        })
        if node.left:
            edges.append({"from": node.id, "to": node.left.id})
            traverse(node.left)
        if node.right:
            edges.append({"from": node.id, "to": node.right.id})
            traverse(node.right)

    traverse(root)
    return {
        "nodes":          nodes,
        "edges":          edges,
        "step":           step,
        "highlight_path": highlight_ids,
    }


def bst_operations(operation: str, value: int, tree_data: Optional[List] = None) -> List[Dict[str, Any]]:
    snapshots = []
    root = None

    # Reconstruct tree from serialized data
    if tree_data:
        def _rebuild(items):
            r = None
            for v in items:
                r = _insert_node(r, v)
            return r

        def _insert_node(node, v):
            if not node:
                return BSTNode(v)
            if v < node.value:
                node.left = _insert_node(node.left, v)
            elif v > node.value:
                node.right = _insert_node(node.right, v)
            return node

        root = _rebuild(tree_data)

    if operation == "insert":
        path = []

        def _insert(node, v):
            if not node:
                new_node = BSTNode(v)
                path.append(new_node.id)
                snapshots.append(tree_to_snapshot(
                    new_node if root is None else _find_root(),
                    highlight_ids=path[:],
                    state_map={new_node.id: "active"},
                    step=f"Inserted {v}"
                ))
                return new_node
            path.append(node.id)
            if v < node.value:
                snapshots.append(tree_to_snapshot(
                    _find_root(),
                    highlight_ids=path[:],
                    state_map={node.id: "active"},
                    step=f"Comparing {v} < {node.value}, going left"
                ))
                node.left = _insert(node.left, v)
            elif v > node.value:
                snapshots.append(tree_to_snapshot(
                    _find_root(),
                    highlight_ids=path[:],
                    state_map={node.id: "active"},
                    step=f"Comparing {v} > {node.value}, going right"
                ))
                node.right = _insert(node.right, v)
            else:
                snapshots.append(tree_to_snapshot(
                    _find_root(),
                    highlight_ids=path[:],
                    state_map={node.id: "found"},
                    step=f"Value {v} already exists"
                ))
            return node

        # Need a mutable root reference
        root_holder = [root]

        def _find_root():
            return root_holder[0]

        if not root:
            new_node = BSTNode(value)
            root_holder[0] = new_node
            snapshots.append(tree_to_snapshot(
                new_node,
                highlight_ids=[new_node.id],
                state_map={new_node.id: "active"},
                step=f"Inserted {value} as root"
            ))
        else:
            def _ins(node, v):
                if not node:
                    new_node = BSTNode(v)
                    path.append(new_node.id)
                    return new_node
                path.append(node.id)
                if v < node.value:
                    snapshots.append(tree_to_snapshot(
                        root_holder[0],
                        highlight_ids=path[:],
                        state_map={node.id: "active"},
                        step=f"Comparing {v} < {node.value}, going left"
                    ))
                    node.left = _ins(node.left, v)
                elif v > node.value:
                    snapshots.append(tree_to_snapshot(
                        root_holder[0],
                        highlight_ids=path[:],
                        state_map={node.id: "active"},
                        step=f"Comparing {v} > {node.value}, going right"
                    ))
                    node.right = _ins(node.right, v)
                else:
                    snapshots.append(tree_to_snapshot(
                        root_holder[0],
                        highlight_ids=path[:],
                        state_map={node.id: "found"},
                        step=f"Value {v} already exists"
                    ))
                return node

            root_holder[0] = _ins(root_holder[0], value)
            snapshots.append(tree_to_snapshot(
                root_holder[0],
                step=f"Insertion of {value} complete"
            ))

    elif operation == "search":
        if not root:
            snapshots.append({"nodes": [], "edges": [], "step": "Tree is empty", "highlight_path": []})
            return snapshots

        path = []

        def _search(node, v):
            if not node:
                snapshots.append(tree_to_snapshot(
                    root,
                    highlight_ids=path[:],
                    state_map={p: "deleted" for p in path},
                    step=f"{v} not found in tree"
                ))
                return
            path.append(node.id)
            if v == node.value:
                snapshots.append(tree_to_snapshot(
                    root,
                    highlight_ids=path[:],
                    state_map={node.id: "found"},
                    step=f"Found {v}!"
                ))
            elif v < node.value:
                snapshots.append(tree_to_snapshot(
                    root,
                    highlight_ids=path[:],
                    state_map={node.id: "active"},
                    step=f"Comparing {v} < {node.value}, going left"
                ))
                _search(node.left, v)
            else:
                snapshots.append(tree_to_snapshot(
                    root,
                    highlight_ids=path[:],
                    state_map={node.id: "active"},
                    step=f"Comparing {v} > {node.value}, going right"
                ))
                _search(node.right, v)

        _search(root, value)

    elif operation == "delete":
        if not root:
            snapshots.append({"nodes": [], "edges": [], "step": "Tree is empty", "highlight_path": []})
            return snapshots

        root_holder = [root]
        path = []

        def _min_node(node):
            while node.left:
                node = node.left
            return node

        def _delete(node, v):
            if not node:
                snapshots.append(tree_to_snapshot(
                    root_holder[0],
                    step=f"{v} not found in tree"
                ))
                return None
            path.append(node.id)
            if v < node.value:
                snapshots.append(tree_to_snapshot(
                    root_holder[0],
                    highlight_ids=path[:],
                    state_map={node.id: "active"},
                    step=f"Comparing {v} < {node.value}, going left"
                ))
                node.left = _delete(node.left, v)
            elif v > node.value:
                snapshots.append(tree_to_snapshot(
                    root_holder[0],
                    highlight_ids=path[:],
                    state_map={node.id: "active"},
                    step=f"Comparing {v} > {node.value}, going right"
                ))
                node.right = _delete(node.right, v)
            else:
                snapshots.append(tree_to_snapshot(
                    root_holder[0],
                    highlight_ids=path[:],
                    state_map={node.id: "deleted"},
                    step=f"Deleting node {v}"
                ))
                if not node.left:
                    return node.right
                if not node.right:
                    return node.left
                successor = _min_node(node.right)
                node.value = successor.value
                node.right = _delete(node.right, successor.value)
            return node

        root_holder[0] = _delete(root_holder[0], value)
        snapshots.append(tree_to_snapshot(
            root_holder[0],
            step=f"Deletion of {value} complete"
        ))

    elif operation == "inorder":
        if not root:
            snapshots.append({"nodes": [], "edges": [], "step": "Tree is empty", "highlight_path": []})
            return snapshots

        result = []

        def _inorder(node):
            if not node:
                return
            _inorder(node.left)
            result.append(node.value)
            snapshots.append(tree_to_snapshot(
                root,
                highlight_ids=[node.id],
                state_map={node.id: "active"},
                step=f"Visiting {node.value} — in-order: {result[:]}"
            ))
            _inorder(node.right)

        _inorder(root)
        snapshots.append(tree_to_snapshot(
            root,
            step=f"In-order traversal complete: {result}"
        ))

    return snapshots


def serialize_tree(root) -> List[int]:
    if not root:
        return []
    result = []

    def _inorder(node):
        if not node:
            return
        _inorder(node.left)
        result.append(node.value)
        _inorder(node.right)

    _inorder(root)
    return result
