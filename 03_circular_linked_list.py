class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    """Singly circular linked list that keeps a pointer to the tail."""

    def __init__(self):
        self.tail = None
        self.size = 0

    def insert_at_beginning(self, data):
        node = Node(data)
        if not self.tail:
            node.next = node
            self.tail = node
        else:
            node.next = self.tail.next
            self.tail.next = node
        self.size += 1

    def insert_at_end(self, data):
        self.insert_at_beginning(data)
        self.tail = self.tail.next   # new node becomes tail

    def delete_value(self, value):
        if not self.tail:
            return False
        prev, cur = self.tail, self.tail.next
        for _ in range(self.size):
            if cur.data == value:
                if self.size == 1:
                    self.tail = None
                else:
                    prev.next = cur.next
                    if cur is self.tail:
                        self.tail = prev
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def search(self, value):
        if not self.tail:
            return -1
        cur = self.tail.next
        for i in range(self.size):
            if cur.data == value:
                return i
            cur = cur.next
        return -1

    def display(self):
        if not self.tail:
            print("(empty)")
            return
        items, cur = [], self.tail.next
        for _ in range(self.size):
            items.append(str(cur.data))
            cur = cur.next
        print(" -> ".join(items) + " -> (back to head)")


if __name__ == "__main__":
    cll = CircularLinkedList()
    cll.insert_at_end(1)
    cll.insert_at_end(2)
    cll.insert_at_end(3)
    cll.insert_at_beginning(0)
    cll.display()                 # 0 -> 1 -> 2 -> 3
    cll.delete_value(2)
    cll.display()                 # 0 -> 1 -> 3
    print("Search 3:", cll.search(3))
