class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def insert_at_beginning(self, data):
        node = Node(data)
        if not self.head:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self.size += 1

    def insert_at_end(self, data):
        node = Node(data)
        if not self.tail:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.size += 1

    def insert_at_position(self, pos, data):
        if pos < 0 or pos > self.size:
            raise IndexError("Invalid position")
        if pos == 0:
            return self.insert_at_beginning(data)
        if pos == self.size:
            return self.insert_at_end(data)
        cur = self.head
        for _ in range(pos):
            cur = cur.next
        node = Node(data)
        node.prev, node.next = cur.prev, cur
        cur.prev.next = node
        cur.prev = node
        self.size += 1

    def delete_value(self, value):
        cur = self.head
        while cur and cur.data != value:
            cur = cur.next
        if not cur:
            return False
        if cur.prev:
            cur.prev.next = cur.next
        else:
            self.head = cur.next
        if cur.next:
            cur.next.prev = cur.prev
        else:
            self.tail = cur.prev
        self.size -= 1
        return True

    def search(self, value):
        cur, idx = self.head, 0
        while cur:
            if cur.data == value:
                return idx
            cur = cur.next
            idx += 1
        return -1

    def reverse(self):
        cur = self.head
        while cur:
            cur.prev, cur.next = cur.next, cur.prev
            cur = cur.prev
        self.head, self.tail = self.tail, self.head

    def display_forward(self):
        items, cur = [], self.head
        while cur:
            items.append(str(cur.data))
            cur = cur.next
        print("None <-> " + " <-> ".join(items) + " <-> None")

    def display_backward(self):
        items, cur = [], self.tail
        while cur:
            items.append(str(cur.data))
            cur = cur.prev
        print("None <-> " + " <-> ".join(items) + " <-> None")


if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.insert_at_end(10)
    dll.insert_at_end(30)
    dll.insert_at_beginning(5)
    dll.insert_at_position(2, 20)
    dll.display_forward()
    dll.display_backward()
    dll.delete_value(20)
    dll.reverse()
    dll.display_forward()
    print("Size:", dll.size)
