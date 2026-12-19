class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def insert_at_beginning(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node
        self.size += 1

    def insert_at_end(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node
        self.size += 1

    def insert_at_position(self, pos, data):
        if pos < 0 or pos > self.size:
            raise IndexError("Invalid position")
        if pos == 0:
            return self.insert_at_beginning(data)
        cur = self.head
        for _ in range(pos - 1):
            cur = cur.next
        node = Node(data)
        node.next = cur.next
        cur.next = node
        self.size += 1

    def delete_value(self, value):
        if not self.head:
            return False
        if self.head.data == value:
            self.head = self.head.next
            self.size -= 1
            return True
        cur = self.head
        while cur.next and cur.next.data != value:
            cur = cur.next
        if cur.next:
            cur.next = cur.next.next
            self.size -= 1
            return True
        return False

    def delete_at_position(self, pos):
        if pos < 0 or pos >= self.size:
            raise IndexError("Invalid position")
        if pos == 0:
            self.head = self.head.next
        else:
            cur = self.head
            for _ in range(pos - 1):
                cur = cur.next
            cur.next = cur.next.next
        self.size -= 1

    def search(self, value):
        cur, idx = self.head, 0
        while cur:
            if cur.data == value:
                return idx
            cur = cur.next
            idx += 1
        return -1

    def reverse(self):
        prev, cur = None, self.head
        while cur:
            cur.next, prev, cur = prev, cur, cur.next
        self.head = prev

    def display(self):
        items, cur = [], self.head
        while cur:
            items.append(str(cur.data))
            cur = cur.next
        print(" -> ".join(items) + " -> None")


if __name__ == "__main__":
    ll = SinglyLinkedList()
    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_beginning(5)
    ll.insert_at_position(2, 15)
    ll.display()                      # 5 -> 10 -> 15 -> 20 -> None
    print("Search 15:", ll.search(15))
    ll.delete_value(10)
    ll.delete_at_position(0)
    ll.display()                      # 15 -> 20 -> None
    ll.reverse()
    ll.display()                      # 20 -> 15 -> None
    print("Size:", ll.size)
