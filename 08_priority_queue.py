class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None


class PriorityQueue:
    """Lower number = higher priority. Linked list kept sorted by priority.
    Equal priorities are served in FIFO order."""

    def __init__(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.head is None

    def enqueue(self, data, priority):
        node = Node(data, priority)
        if not self.head or priority < self.head.priority:
            node.next = self.head
            self.head = node
        else:
            cur = self.head
            while cur.next and cur.next.priority <= priority:
                cur = cur.next
            node.next = cur.next
            cur.next = node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Priority queue is empty")
        node = self.head
        self.head = node.next
        self.size -= 1
        return node.data, node.priority

    def peek(self):
        if self.is_empty():
            raise IndexError("Priority queue is empty")
        return self.head.data, self.head.priority

    def display(self):
        items, cur = [], self.head
        while cur:
            items.append(f"({cur.data}, p={cur.priority})")
            cur = cur.next
        print(" -> ".join(items) if items else "(empty)")


if __name__ == "__main__":
    pq = PriorityQueue()
    pq.enqueue("write report", 3)
    pq.enqueue("fix bug", 1)
    pq.enqueue("email", 2)
    pq.enqueue("deploy", 1)
    pq.display()
    while not pq.is_empty():
        print("Serving:", pq.dequeue())
