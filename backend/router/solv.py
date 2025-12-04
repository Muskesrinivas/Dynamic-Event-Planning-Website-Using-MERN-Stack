class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        pass


class LinkedList:
    def __init__(self):
        self.head = None


def printog(self):
    temp = self.head
    while temp:
        print(temp.data, end="->")
        temp = temp.next
        print("None")


def reverse(self):
    prev = None
    current = self.head
    while current:
        next = current.next
        current.next = prev
        prev = current
        current = next
    self.head = prev
