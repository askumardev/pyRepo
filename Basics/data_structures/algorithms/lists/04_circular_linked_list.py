# Circular singly linked list

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
            node.next = self.head
            return

        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = node
        node.next = self.head

    def display(self, limit=None):
        if self.head is None:
            return

        current = self.head
        count = 0
        while True:
            print(current.data, end=" ")
            count += 1
            current = current.next
            if current == self.head or (limit is not None and count == limit):
                break
        print()


linked_list = CircularLinkedList()
for value in [1, 2, 3, 4]:
    linked_list.append(value)
linked_list.display(limit=8)

# python3 Basics/data_structures/algorithms/lists/04_circular_linked_list.py
