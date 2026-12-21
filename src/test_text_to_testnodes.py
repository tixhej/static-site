import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from splitnodes import split_nodes_delimiter, split_nodes_image, split_nodes_link
from text_to_textnodes import text_to_textnodes

class TestTextNode(unittest.TestCase):
    def test_with_bold(self):
        text = "This is text with **bolded** word"
        output_nodes = text_to_textnodes(text)   
        self.assertListEqual(
            [
                TextNode("This is text with ", TextType.TEXT),
                TextNode("bolded", TextType.BOLD),
                TextNode(" word", TextType.TEXT),
            ],
            output_nodes,
        )

    def test_empty(self):
        text = ""
        output_nodes = text_to_textnodes(text)   
        self.assertListEqual(
            [],
            output_nodes,
        )   

    def test_three_images(self):
        text = "Look at ![image](https://i.imgur.com/zjjcJKZ.png) and ![second image](https://i.imgur.com/3elNhQu.png) and ![third image](https://i.imgur.com/3elNhQu.png)"
        output_nodes = text_to_textnodes(text)   
        self.assertListEqual(
            [
                TextNode("Look at ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("third image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),

            ],
            output_nodes,
        )   