class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Deque:
    """Double-ended queue built on a doubly linked list."""

    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def add_front(self, data):
        node = Node(data)
        if self.is_empty():
            self.front = self.rear = node
        else:
            node.next = self.front
            self.front.prev = node
            self.front = node
        self.size += 1

    def add_rear(self, data):
        node = Node(data)
        if self.is_empty():
            self.front = self.rear = node
        else:
            node.prev = self.rear
            self.rear.next = node
            self.rear = node
        self.size += 1

    def remove_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        data = self.front.data
        self.front = self.front.next
        if self.front:
            self.front.prev = None
        else:
            self.rear = None
        self.size -= 1
        return data

    def remove_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        data = self.rear.data
        self.rear = self.rear.prev
        if self.rear:
            self.rear.next = None
        else:
            self.front = None
        self.size -= 1
        return data

    def peek_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self.front.data

    def peek_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        return self.rear.data

    def display(self):
        items, cur = [], self.front
        while cur:
            items.append(str(cur.data))
            cur = cur.next
        print("FRONT <-> " + " <-> ".join(items) + " <-> REAR" if items else "(empty)")


if __name__ == "__main__":
    d = Deque()
    d.add_rear(2)
    d.add_rear(3)
    d.add_front(1)
    d.add_front(0)
    d.display()
    print("Remove front:", d.remove_front())
    print("Remove rear :", d.remove_rear())
    d.display()
