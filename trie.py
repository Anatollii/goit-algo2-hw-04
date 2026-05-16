class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, key, value=None):
        if not isinstance(key, str) or key == "":
            raise TypeError(
                f"Illegal argument for put: key = {key} must be a non-empty string"
            )

        current = self.root

        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.value = value

    def get(self, key):
        if not isinstance(key, str) or key == "":
            raise TypeError(
                f"Illegal argument for get: key = {key} must be a non-empty string"
            )

        current = self.root

        for char in key:
            if char not in current.children:
                return None

            current = current.children[char]

        return current.value

    def keys_with_prefix(self, prefix):
        if not isinstance(prefix, str):
            raise TypeError(
                f"Illegal argument for keys_with_prefix: prefix = {prefix} must be a string"
            )

        current = self.root

        for char in prefix:
            if char not in current.children:
                return []

            current = current.children[char]

        result = []
        self._collect(current, prefix, result)
        return result

    def _collect(self, node, prefix, result):
        if node.value is not None:
            result.append(prefix)

        for char, child in node.children.items():
            self._collect(child, prefix + char, result)