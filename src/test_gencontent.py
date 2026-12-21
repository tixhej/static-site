import unittest

from gencontent import extract_title


class TestExtractText(unittest.TestCase):

    def test_two_h1s(self):
        h1 = extract_title("""
# What's up Mr. Shark
# Howdy
"""
        )
        self.assertEqual(h1, "What's up Mr. Shark")

    def test_no_h1s(self):
        with self.assertRaises(Exception):
            extract_title("""
What's up Mr. Shark
## Blog posts
"""
)

    def test_text_before_h1(self):
        h1 = extract_title("""
What's up Mr. Shark
# Blog posts
"""
    )
        self.assertEqual(h1, "Blog posts")

    def test_h1_with_bold(self):
        h1 = extract_title("""
# What's *up* Mr. Shark
Blog posts
"""
)
        self.assertEqual(h1, "What's *up* Mr. Shark")
