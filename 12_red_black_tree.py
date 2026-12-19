RED, BLACK = True, False


class Node:
    def __init__(self, key, color=RED, nil=None):
        self.key = key
        self.color = color
        self.left = nil
        self.right = nil
        self.parent = nil


class RedBlackTree:
    """Red-Black tree with insert, delete, search, traversal (CLRS style)."""

    def __init__(self):
        self.NIL = Node(None, BLACK)
        self.NIL.left = self.NIL.right = self.NIL.parent = self.NIL
        self.root = self.NIL

    # ---- rotations ----
    def _left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left is not self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is self.NIL:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _right_rotate(self, x):
        y = x.left
        x.left = y.right
        if y.right is not self.NIL:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is self.NIL:
            self.root = y
        elif x is x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    # ---- insert ----
    def insert(self, key):
        z = Node(key, RED, self.NIL)
        y, x = self.NIL, self.root
        while x is not self.NIL:
            y = x
            if key == x.key:
                return                       # ignore duplicates
            x = x.left if key < x.key else x.right
        z.parent = y
        if y is self.NIL:
            self.root = z
        elif key < y.key:
            y.left = z
        else:
            y.right = z
        self._insert_fixup(z)

    def _insert_fixup(self, z):
        while z.parent.color == RED:
            if z.parent is z.parent.parent.left:
                uncle = z.parent.parent.right
                if uncle.color == RED:                       # Case 1
                    z.parent.color = uncle.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z is z.parent.right:                  # Case 2
                        z = z.parent
                        self._left_rotate(z)
                    z.parent.color = BLACK                   # Case 3
                    z.parent.parent.color = RED
                    self._right_rotate(z.parent.parent)
            else:
                uncle = z.parent.parent.left
                if uncle.color == RED:
                    z.parent.color = uncle.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z is z.parent.left:
                        z = z.parent
                        self._right_rotate(z)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self._left_rotate(z.parent.parent)
        self.root.color = BLACK

    # ---- delete ----
    def _transplant(self, u, v):
        if u.parent is self.NIL:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def _minimum(self, x):
        while x.left is not self.NIL:
            x = x.left
        return x

    def delete(self, key):
        z = self._find(key)
        if z is self.NIL:
            return False
        y, y_color = z, z.color
        if z.left is self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right is self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)
            y_color = y.color
            x = y.right
            if y.parent is z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        if y_color == BLACK:
            self._delete_fixup(x)
        return True

    def _delete_fixup(self, x):
        while x is not self.root and x.color == BLACK:
            if x is x.parent.left:
                w = x.parent.right
                if w.color == RED:
                    w.color = BLACK
                    x.parent.color = RED
                    self._left_rotate(x.parent)
                    w = x.parent.right
                if w.left.color == BLACK and w.right.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.right.color == BLACK:
                        w.left.color = BLACK
                        w.color = RED
                        self._right_rotate(w)
                        w = x.parent.right
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.right.color = BLACK
                    self._left_rotate(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if w.color == RED:
                    w.color = BLACK
                    x.parent.color = RED
                    self._right_rotate(x.parent)
                    w = x.parent.left
                if w.right.color == BLACK and w.left.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.left.color == BLACK:
                        w.right.color = BLACK
                        w.color = RED
                        self._left_rotate(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.left.color = BLACK
                    self._right_rotate(x.parent)
                    x = self.root
        x.color = BLACK

    # ---- search / traversal ----
    def _find(self, key):
        n = self.root
        while n is not self.NIL and key != n.key:
            n = n.left if key < n.key else n.right
        return n

    def search(self, key):
        return self._find(key) is not self.NIL

    def inorder(self):
        out = []
        def go(n):
            if n is not self.NIL:
                go(n.left)
                out.append((n.key, "R" if n.color == RED else "B"))
                go(n.right)
        go(self.root)
        return out

    def height(self):
        def go(n):
            return 0 if n is self.NIL else 1 + max(go(n.left), go(n.right))
        return go(self.root)

    def is_valid(self):
        """Checks the red-black properties (useful for testing)."""
        if self.root.color != BLACK:
            return False
        def check(n):
            if n is self.NIL:
                return 1
            if n.color == RED and (n.left.color == RED or n.right.color == RED):
                return -1
            l, r = check(n.left), check(n.right)
            if l == -1 or r == -1 or l != r:
                return -1
            return l + (1 if n.color == BLACK else 0)
        return check(self.root) != -1


if __name__ == "__main__":
    t = RedBlackTree()
    for k in (10, 20, 30, 15, 25, 5, 1, 8, 40, 50):
        t.insert(k)
    print("Inorder (key, color):", t.inorder())
    print("Root:", t.root.key, "| Height:", t.height(), "| Valid:", t.is_valid())
    t.delete(20)
    t.delete(10)
    print("After deleting 20, 10:", [k for k, _ in t.inorder()], "| Valid:", t.is_valid())
    print("Search 25:", t.search(25), "| Search 20:", t.search(20))
