# Singly Linear Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at end
    def append(self, data):
        new_node = Node(data)

        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    # Insert at given position
    def insert(self, data, pos):
        new_node = Node(data)

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
        else:
            p = 1
            temp = self.head

            while p != pos - 1:
                temp = temp.next
                p += 1

            new_node.next = temp.next
            temp.next = new_node

    # Delete by value
    def delete(self, value):
        if self.head == None:
            print("List is empty")
            return

        temp = self.head
        prev = None

        if temp.data == value:
            self.head = self.head.next
            return

        while temp and temp.data != value:
            prev = temp
            temp = temp.next

        if temp == None:
            print("Value is not present in the list")
            return

        prev.next = temp.next
        temp = None

    # Display
    def display(self):
        temp = self.head

        print("List elements:")
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()


# Object creation
list1 = LinkedList()

# Append
list1.append(10)
list1.append(20)
list1.append(30)
list1.append(40)
list1.append(55)
list1.append(65)

list1.display()

# Insert
list1.insert(34, 7)
list1.display()

# Delete
list1.delete(650)
list1.display()