"""Contains A Singly LinkedList implementation"""
from enum import nonmember


class Node:
    """Represents a node in a Linked List"""
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """Implements a singly Linked List"""
    def __init__(self, value=None):
        if value is not None:
            new_node = Node(value)
            self.head = new_node
            self.tail = new_node
            self.length = 1
        else:
            self.head = None
            self.tail = None
            self.length = 0

    def print_list(self):
        """Prints the Linked List's elements one by one"""
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def append(self, value):
        """Add a new node to the end of the Linked List"""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True
