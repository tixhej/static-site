import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):

    def test_prop_1_prop(self):
            node = HTMLNode(props={" href":"https://google.com"})
            expected_string = ' href="https://google.com"'
            self.assertEqual(node.props_to_html(), expected_string)

    def test_prop_no_prop(self):
            node = HTMLNode(tag="a", value="Click me")
            expected_string = ''
            self.assertEqual(node.props_to_html(), expected_string)

    def test_prop_multiple_props(self):
            node = HTMLNode(tag="p", value="monkey anus", props={"class": "bigger", "id": "evilmonkey"})
            expected_string = 'class="bigger" id="evilmonkey"'
            self.assertEqual(node.props_to_html(), expected_string)

