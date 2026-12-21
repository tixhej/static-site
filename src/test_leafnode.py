import unittest
from htmlnode import LeafNode

class TestLeafNode(unittest.TestCase):

    def test_prop_1_prop(self):
        node = LeafNode(tag="a", value="Click me", props={"href": "https://google.com"})
        expected_string = f'<ahref="https://google.com">Click me</a>'
        self.assertEqual(node.to_html(), expected_string)

    def test_no_tag_val_error(self):
        with self.assertRaises(ValueError):
            node = LeafNode(tag="p", value=None)
            node.to_html()

    def test_tag_with_text(self):
        node = LeafNode(tag="p", value="monkey anus")
        expected_string = f'<p>monkey anus</p>'
        self.assertEqual(node.to_html(), expected_string)

    def test_no_tag_with_text(self):
        node = LeafNode(tag=None, value="monkey anus")
        expected_string = f'monkey anus'
        self.assertEqual(node.to_html(), expected_string)