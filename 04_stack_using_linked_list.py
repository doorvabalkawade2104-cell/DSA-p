class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def is_empty(self):
        return self.top is None

    def push(self, data):
        node = Node(data)
        node.next = self.top
        self.top = node
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow")
        data = self.top.data
        self.top = self.top.next
        self.size -= 1
        return data

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.top.data

    def display(self):
        items, cur = [], self.top
        while cur:
            items.append(str(cur.data))
            cur = cur.next
        print("TOP -> " + " | ".join(items) if items else "(empty)")


if __name__ == "__main__":
    s = Stack()
    for x in (10, 20, 30):
        s.push(x)
    s.display()
    print("Peek:", s.peek())
    print("Pop:", s.pop())
    s.display()
    print("Size:", s.size)
