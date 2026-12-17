# Doubly linked list

class Node:
    def __init__(self, data):
        self.data = data
        self.previous = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = node
        node.previous = current

    def display_forward(self):
        current = self.head
        while current:
            print(current.data, end=" ")
            current = current.next
        print()

    def display_backward(self):
        if self.head is None:
            return
        current = self.head
        while current.next:
            current = current.next
        while current:
            print(current.data, end=" ")
            current = current.previous
        print()


linked_list = DoublyLinkedList()
for value in [10, 20, 30]:
    linked_list.append(value)

linked_list.display_forward()
linked_list.display_backward()

# python3 Basics/data_structures/algorithms/lists/03_doubly_linked_list.py
