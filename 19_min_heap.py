class MinHeap:
    def __init__(self, items=None):
        self.heap = []
        if items:
            self.heap = list(items)
            for i in range(len(self.heap) // 2 - 1, -1, -1):   # build-heap O(n)
                self._sift_down(i)

    def __len__(self):
        return len(self.heap)

    def peek(self):
        if not self.heap:
            raise IndexError("Heap is empty")
        return self.heap[0]

    def insert(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)

    def extract_min(self):
        if not self.heap:
            raise IndexError("Heap is empty")
        root = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self._sift_down(0)
        return root

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[i] < self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        n = len(self.heap)
        while True:
            smallest, l, r = i, 2 * i + 1, 2 * i + 2
            if l < n and self.heap[l] < self.heap[smallest]:
                smallest = l
            if r < n and self.heap[r] < self.heap[smallest]:
                smallest = r
            if smallest == i:
                break
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest


def heap_sort_ascending(arr):
    h = MinHeap(arr)
    return [h.extract_min() for _ in range(len(h))]


if __name__ == "__main__":
    h = MinHeap()
    for x in (15, 10, 20, 5, 8, 30, 2):
        h.insert(x)
    print("Heap array:", h.heap)
    print("Min:", h.peek())
    print("Extract order:", [h.extract_min() for _ in range(len(h))])
    print("Heap sort:", heap_sort_ascending([9, 4, 7, 1, 8, 2]))
