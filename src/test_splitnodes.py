import unittest

from splitnodes import (
    split_nodes_delimiter, split_nodes_image, split_nodes_link
)
from textnode import TextNode, TextType

class TestInlineMarkdown(unittest.TestCase):

    def test_split_two_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_one_link_one_image(self):
        node = TextNode(
            "This is text with one [link](https://google.com) and then a poopy ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link(split_nodes_image([node]))
        self.assertListEqual(
            [
                TextNode("This is text with one ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://google.com"),
                TextNode(" and then a poopy ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_one_image_one_link(self):
        node = TextNode(
            "This is text with one ![image](https://i.imgur.com/zjjcJKZ.png) and then a poopy [link](https://google.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image(split_nodes_link([node]))
        self.assertListEqual(
            [
                TextNode("This is text with one ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and then a poopy ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://google.com"),
            ],
            new_nodes,
        )

    def start_with_image(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png) is all about the rizz",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])   
        self.assertListEqual(
            [
                TextNode("![image]", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" is all about the rizz", TextType.TEXT),
            ],
            new_nodes,
        )

    def end_with_with_image(self):
        node = TextNode(
            "The rizz is all about ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])   
        self.assertListEqual(
            [
                TextNode("The rizz is all about ", TextType.TEXT),
                TextNode("![image]", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def passthrough_regular(self):
        node = TextNode(
            "The rizz is all about butt anus",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])   
        self.assertListEqual(
            [
                TextNode("The rizz is all about butt anus", TextType.TEXT),
            ],
            new_nodes,
        )

    def passthrough_bold(self):
        node = TextNode(
            "The rizz is all about butt anus",
            TextType.BOLD,
        )
        new_nodes = split_nodes_image([node])   
        self.assertListEqual(
            [
                TextNode("The rizz is all about butt anus", TextType.BOLD),
            ],
            new_nodes,
        )

    def multiple_nodes(self):
        old_nodes = [TextNode("The rizz is all about butt anus", TextType.BOLD), TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)", TextType.TEXT)]
        new_nodes = split_nodes_image(old_nodes)
       
        self.assertListEqual(
            [
                TextNode("The rizz is all about butt anus", TextType.BOLD),
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )