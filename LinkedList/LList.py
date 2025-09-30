"""Contains A Singly Linked List implementation"""
class Node:
    """Represents a node in a Linked List"""
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """Implements a singly Linked List"""
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1