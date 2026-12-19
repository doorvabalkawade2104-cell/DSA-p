class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        node = Node(data)
        if self.rear:
            self.rear.next = node
        else:
            self.front = node
        self.rear = node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue underflow")
        data = self.front.data
        self.front = self.front.next
        if not self.front:
            self.rear = None
        self.size -= 1
        return data

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.front.data

    def display(self):
        items, cur = [], self.front
        while cur:
            items.append(str(cur.data))
            cur = cur.next
        print("FRONT -> " + " -> ".join(items) + " <- REAR" if items else "(empty)")


if __name__ == "__main__":
    q = Queue()
    for x in (1, 2, 3, 4):
        q.enqueue(x)
    q.display()
    print("Dequeue:", q.dequeue())
    print("Front:", q.peek())
    q.display()
    print("Size:", q.size)
