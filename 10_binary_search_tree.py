class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if not node:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node                      # duplicates ignored

    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if not node:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            succ = self._min_node(node.right)     # inorder successor
            node.key = succ.key
            node.right = self._delete(node.right, succ.key)
        return node

    def _min_node(self, node):
        while node.left:
            node = node.left
        return node

    def minimum(self):
        return self._min_node(self.root).key if self.root else None

    def maximum(self):
        node = self.root
        while node and node.right:
            node = node.right
        return node.key if node else None

    def height(self, node="root"):
        if node == "root":
            node = self.root
        if not node:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))

    def inorder(self, node="root"):
        if node == "root":
            node = self.root
        return self.inorder(node.left) + [node.key] + self.inorder(node.right) if node else []

    def preorder(self, node="root"):
        if node == "root":
            node = self.root
        return [node.key] + self.preorder(node.left) + self.preorder(node.right) if node else []

    def postorder(self, node="root"):
        if node == "root":
            node = self.root
        return self.postorder(node.left) + self.postorder(node.right) + [node.key] if node else []


if __name__ == "__main__":
    t = BST()
    for k in (50, 30, 70, 20, 40, 60, 80):
        t.insert(k)
    print("Inorder  :", t.inorder())
    print("Preorder :", t.preorder())
    print("Postorder:", t.postorder())
    print("Search 60:", t.search(60), "| Search 65:", t.search(65))
    print("Min/Max  :", t.minimum(), t.maximum())
    print("Height   :", t.height())
    t.delete(50)
    print("After deleting 50:", t.inorder())
