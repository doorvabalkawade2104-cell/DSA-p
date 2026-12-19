class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    # ---- helpers ----
    def _h(self, n):
        return n.height if n else 0

    def _update(self, n):
        n.height = 1 + max(self._h(n.left), self._h(n.right))

    def _balance(self, n):
        return self._h(n.left) - self._h(n.right) if n else 0

    def _rotate_right(self, y):
        x = y.left
        y.left, x.right = x.right, y
        self._update(y)
        self._update(x)
        return x

    def _rotate_left(self, x):
        y = x.right
        x.right, y.left = y.left, x
        self._update(x)
        self._update(y)
        return y

    def _rebalance(self, n):
        self._update(n)
        b = self._balance(n)
        if b > 1:                                  # left heavy
            if self._balance(n.left) < 0:          # Left-Right
                n.left = self._rotate_left(n.left)
            return self._rotate_right(n)           # Left-Left
        if b < -1:                                 # right heavy
            if self._balance(n.right) > 0:         # Right-Left
                n.right = self._rotate_right(n.right)
            return self._rotate_left(n)            # Right-Right
        return n

    # ---- operations ----
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, n, key):
        if not n:
            return Node(key)
        if key < n.key:
            n.left = self._insert(n.left, key)
        elif key > n.key:
            n.right = self._insert(n.right, key)
        else:
            return n
        return self._rebalance(n)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, n, key):
        if not n:
            return None
        if key < n.key:
            n.left = self._delete(n.left, key)
        elif key > n.key:
            n.right = self._delete(n.right, key)
        else:
            if not n.left:
                return n.right
            if not n.right:
                return n.left
            s = n.right
            while s.left:
                s = s.left
            n.key = s.key
            n.right = self._delete(n.right, s.key)
        return self._rebalance(n)

    def search(self, key):
        n = self.root
        while n:
            if key == n.key:
                return True
            n = n.left if key < n.key else n.right
        return False

    def inorder(self, n="root"):
        if n == "root":
            n = self.root
        return self.inorder(n.left) + [n.key] + self.inorder(n.right) if n else []

    def preorder(self, n="root"):
        if n == "root":
            n = self.root
        return [n.key] + self.preorder(n.left) + self.preorder(n.right) if n else []

    def height(self):
        return self._h(self.root)


if __name__ == "__main__":
    t = AVLTree()
    for k in range(1, 11):          # sorted input would make a plain BST skewed
        t.insert(k)
    print("Inorder :", t.inorder())
    print("Preorder:", t.preorder())
    print("Height  :", t.height(), "(a plain BST would be 10)")
    t.delete(4)
    t.delete(8)
    print("After deletes:", t.inorder(), "| height:", t.height())
    print("Search 5:", t.search(5), "| Search 8:", t.search(8))
