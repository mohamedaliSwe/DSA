"""Contains Tests for the LinkedList class"""
import io
from unittest import TestCase
from unittest.mock import patch
from LinkedList import LinkedList, Node


class TestNode(TestCase):
    """Tests the Node class"""

    def setUp(self):
        self.node1 = Node(100)
        self.node2 = Node(250)

    def test_node_value(self):
        self.assertEqual(self.node1.value, 100)

    def test_node_next(self):
        self.assertIsNone(self.node1.next)
        self.node1.next = self.node2
        self.assertEqual(self.node1.next, self.node2)


class TestLinkedList(TestCase):
    """Tests the Linked List class"""
    def setUp(self):
        self.empty_linked_list = LinkedList()
        self.linked_list = LinkedList(10)

    def test_linkedlist_creation(self):
        self.assertEqual(self.linked_list.head.value, 10)
        self.assertEqual(self.linked_list.tail.value, 10)
        self.assertEqual(self.linked_list.length, 1)

    def test_head(self):
        self.assertEqual(self.linked_list.head.value, 10)

    def test_tail(self):
        self.assertEqual(self.linked_list.tail.value, 10)

    def test_length(self):
        self.assertEqual(self.linked_list.length, 1)

    def test_print_list(self):
        with patch('sys.stdout', new=io.StringIO()) as test_output:
            self.linked_list.print_list()
            self.assertEqual(test_output.getvalue(), "10\n")

    def test_append_empty(self):
        self.assertIsNone(self.empty_linked_list.head)
        self.assertIsNone(self.empty_linked_list.tail)
        self.assertEqual(self.empty_linked_list.length, 0)

        self.empty_linked_list.append(40)
        self.assertEqual(self.empty_linked_list.head.value, 40)
        self.assertEqual(self.empty_linked_list.tail.value, 40)
        self.assertEqual(self.empty_linked_list.length, 1)

    def test_append_non_empty(self):
        self.linked_list.append(40)
        self.assertEqual(self.linked_list.head.next.value, 40)
        self.assertEqual(self.linked_list.tail.value, 40)
        self.assertEqual(self.linked_list.length, 2)

    def test_append_multiple(self):
        nodes_list = [80, 65, 30]

        for value in nodes_list:
            self.empty_linked_list.append(value)

        self.assertEqual(self.empty_linked_list.head.value, 80)
        self.assertEqual(self.empty_linked_list.head.next.value, 65)
        self.assertEqual(self.empty_linked_list.tail.value, 30)
        self.assertEqual(self.empty_linked_list.length, 3)
