class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.rear = -1
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.capacity

    def enqueue(self, item):
        if self.is_full():
            raise OverflowError("Queue is full")
        self.rear = (self.rear + 1) % self.capacity
        self.data[self.rear] = item
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        item = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.count -= 1
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.data[self.front]

    def display(self):
        items = [self.data[(self.front + i) % self.capacity] for i in range(self.count)]
        print("Queue:", items, "| raw array:", self.data)


if __name__ == "__main__":
    cq = CircularQueue(4)
    for x in (1, 2, 3, 4):
        cq.enqueue(x)
    cq.display()
    print("Full?", cq.is_full())
    print("Dequeue:", cq.dequeue(), cq.dequeue())
    cq.enqueue(5)
    cq.enqueue(6)        # wraps around
    cq.display()
