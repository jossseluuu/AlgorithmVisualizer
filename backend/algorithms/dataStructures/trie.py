from typing import List, Dict, Any, Optional


class TrieNode:
    def __init__(self, char=""):
        self.char = char
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end = False
        self.id = id(self)


def _layout_trie(root: TrieNode):
    coords = {}
    counter = [0]

    def _dfs(node, depth):
        # First recurse into children, then assign x based on in-order counter
        for child in node.children.values():
            _dfs(child, depth + 1)
        coords[node.id] = {"x": counter[0] * 70 + 50, "y": depth * 80 + 60}
        counter[0] += 1

    _dfs(root, 0)
    return coords


def _trie_snapshot(root: TrieNode, highlight_ids: List, state_map: Dict, step: str) -> Dict[str, Any]:
    coords = _layout_trie(root)
    nodes, edges = [], []

    def _traverse(node):
        pos = coords.get(node.id, {"x": 0, "y": 0})
        label = node.char if node.char else "ROOT"
        nodes.append({
            "id":     node.id,
            "value":  label,
            "x":      pos["x"],
            "y":      pos["y"],
            "state":  state_map.get(node.id, "default"),
            "is_end": node.is_end,
        })
        for child in node.children.values():
            edges.append({"from": node.id, "to": child.id})
            _traverse(child)

    _traverse(root)
    return {
        "nodes":          nodes,
        "edges":          edges,
        "step":           step,
        "highlight_path": highlight_ids,
    }


def trie_operations(operation: str, word: str, trie_words: Optional[List[str]] = None) -> List[Dict[str, Any]]:
    snapshots = []
    root = TrieNode()

    if trie_words:
        for w in trie_words:
            node = root
            for ch in w:
                if ch not in node.children:
                    node.children[ch] = TrieNode(ch)
                node = node.children[ch]
            node.is_end = True

    if operation == "insert":
        node = root
        path = [root.id]
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode(ch)
                snapshots.append(_trie_snapshot(
                    root,
                    path[:],
                    {node.id: "active"},
                    f"Creating new node '{ch}'"
                ))
            else:
                snapshots.append(_trie_snapshot(
                    root,
                    path[:],
                    {node.id: "active"},
                    f"Node '{ch}' already exists, following path"
                ))
            node = node.children[ch]
            path.append(node.id)

        node.is_end = True
        snapshots.append(_trie_snapshot(
            root,
            path[:],
            {node.id: "found"},
            f"Marked '{word}' as complete word"
        ))

    elif operation == "search":
        node = root
        path = [root.id]
        found = True

        for ch in word:
            if ch not in node.children:
                snapshots.append(_trie_snapshot(
                    root,
                    path[:],
                    {node.id: "deleted"},
                    f"Character '{ch}' not found — '{word}' not in trie"
                ))
                found = False
                break
            node = node.children[ch]
            path.append(node.id)
            snapshots.append(_trie_snapshot(
                root,
                path[:],
                {node.id: "active"},
                f"Found character '{ch}', continuing..."
            ))

        if found:
            result = "found" if node.is_end else "deleted"
            msg = f"'{word}' found!" if node.is_end else f"'{word}' is a prefix but not a complete word"
            snapshots.append(_trie_snapshot(root, path[:], {node.id: result}, msg))

    elif operation == "autocomplete":
        node = root
        path = [root.id]
        found = True

        for ch in word:
            if ch not in node.children:
                snapshots.append(_trie_snapshot(
                    root, path[:], {node.id: "deleted"},
                    f"Prefix '{word}' not found"
                ))
                found = False
                break
            node = node.children[ch]
            path.append(node.id)
            snapshots.append(_trie_snapshot(
                root, path[:], {node.id: "active"},
                f"Following prefix '{word[:len(path)-1]}'"
            ))

        if found:
            completions = []

            def _collect(n, prefix):
                if n.is_end:
                    completions.append(prefix)
                for ch, child in n.children.items():
                    _collect(child, prefix + ch)

            _collect(node, word)
            snapshots.append(_trie_snapshot(
                root, path[:], {node.id: "found"},
                f"Autocomplete for '{word}': {completions}"
            ))

    elif operation == "delete":
        def _delete(node, w, depth):
            if depth == len(w):
                if node.is_end:
                    node.is_end = False
                    snapshots.append(_trie_snapshot(
                        root, [node.id], {node.id: "deleted"},
                        f"Unmarked end-of-word for '{w}'"
                    ))
                return len(node.children) == 0
            ch = w[depth]
            if ch not in node.children:
                snapshots.append(_trie_snapshot(
                    root, [], {},
                    f"'{w}' not found in trie"
                ))
                return False
            snapshots.append(_trie_snapshot(
                root, [node.children[ch].id], {node.children[ch].id: "active"},
                f"Traversing '{ch}' for deletion"
            ))
            should_delete = _delete(node.children[ch], w, depth + 1)
            if should_delete:
                del node.children[ch]
                snapshots.append(_trie_snapshot(
                    root, [], {},
                    f"Removed node '{ch}' (no longer needed)"
                ))
                return not node.is_end and len(node.children) == 0
            return False

        _delete(root, word, 0)
        snapshots.append(_trie_snapshot(root, [], {}, f"Deletion of '{word}' complete"))

    return snapshots
