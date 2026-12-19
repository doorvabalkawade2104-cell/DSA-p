class SegmentTree:
    """Generic segment tree: pass combine + identity for sum / min / max."""

    def __init__(self, arr, combine, identity):
        self.n = len(arr)
        self.combine = combine
        self.identity = identity
        self.tree = [identity] * (4 * self.n)
        if self.n:
            self._build(arr, 1, 0, self.n - 1)

    def _build(self, arr, node, lo, hi):
        if lo == hi:
            self.tree[node] = arr[lo]
            return
        mid = (lo + hi) // 2
        self._build(arr, 2 * node, lo, mid)
        self._build(arr, 2 * node + 1, mid + 1, hi)
        self.tree[node] = self.combine(self.tree[2 * node], self.tree[2 * node + 1])

    def update(self, idx, value):
        """Point update: arr[idx] = value."""
        self._update(1, 0, self.n - 1, idx, value)

    def _update(self, node, lo, hi, idx, value):
        if lo == hi:
            self.tree[node] = value
            return
        mid = (lo + hi) // 2
        if idx <= mid:
            self._update(2 * node, lo, mid, idx, value)
        else:
            self._update(2 * node + 1, mid + 1, hi, idx, value)
        self.tree[node] = self.combine(self.tree[2 * node], self.tree[2 * node + 1])

    def query(self, left, right):
        """Range query on [left, right] inclusive."""
        return self._query(1, 0, self.n - 1, left, right)

    def _query(self, node, lo, hi, left, right):
        if right < lo or hi < left:
            return self.identity
        if left <= lo and hi <= right:
            return self.tree[node]
        mid = (lo + hi) // 2
        return self.combine(self._query(2 * node, lo, mid, left, right),
                            self._query(2 * node + 1, mid + 1, hi, left, right))


class SumSegmentTree(SegmentTree):
    def __init__(self, arr):
        super().__init__(arr, lambda a, b: a + b, 0)


class MinSegmentTree(SegmentTree):
    def __init__(self, arr):
        super().__init__(arr, min, float("inf"))


class MaxSegmentTree(SegmentTree):
    def __init__(self, arr):
        super().__init__(arr, max, float("-inf"))


if __name__ == "__main__":
    arr = [2, 5, 1, 4, 9, 3]
    s, mn, mx = SumSegmentTree(arr), MinSegmentTree(arr), MaxSegmentTree(arr)
    print("Array:", arr)
    print("Sum [1,4]:", s.query(1, 4))    # 5+1+4+9 = 19
    print("Min [1,4]:", mn.query(1, 4))   # 1
    print("Max [1,4]:", mx.query(1, 4))   # 9
    for tree in (s, mn, mx):
        tree.update(2, 10)                # arr[2] = 10
    print("After arr[2]=10:")
    print("Sum [1,4]:", s.query(1, 4))    # 28
    print("Min [1,4]:", mn.query(1, 4))   # 4
    print("Max [1,4]:", mx.query(1, 4))   # 10
