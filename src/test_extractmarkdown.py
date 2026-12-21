import unittest

from extractmarkdown import extract_markdown_images, extract_markdown_links 


class TestInlineMarkdown(unittest.TestCase):

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images_no_link(self):
            matches = extract_markdown_images(
                "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
            )
            self.assertNotEqual([("image")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.google.com)"
        )
        self.assertListEqual([("link", "https://www.google.com")], matches)

    def test_extract_markdown_images_no_image(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertNotEqual([("https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links_and_images_mixed(self):
        text = "Here is a [link](https://www.boot.dev) and an ![image](https://i.imgur.com/1.png)"
        self.assertListEqual(
            [("link", "https://www.boot.dev")],
            extract_markdown_links(text),
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/1.png")],
            extract_markdown_images(text),
        )

    def test_extract_markdown_no_matches(self):
        text = "Just some plain text with no links or images."
        self.assertListEqual([], extract_markdown_images(text))
        self.assertListEqual([], extract_markdown_links(text))