"""Contains A Singly LinkedList implementation"""


class Node:
    """Represents a node in a LinkedList"""
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """Implements a singly LinkedList"""
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
