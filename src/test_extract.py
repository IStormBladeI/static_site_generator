import unittest
from extract import extract_markdown_images, extract_markdown_links

class TestExtract(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = r"Here is an image: ![alt text](https://example.com/image.png)"
        expected = [("alt text", "https://example.com/image.png")]
        self.assertEqual(extract_markdown_images(text), expected)

        text2 = r"Here are two images: ![first](https://example.com/first.png) and ![second](https://example.com/second.png)"
        expected2 = [("first", "https://example.com/first.png"), ("second", "https://example.com/second.png")]
        self.assertEqual(extract_markdown_images(text2), expected2)

        text3 = r"This is not an image: [alt text](not_a_url)"
        expected3 = []
        self.assertEqual(extract_markdown_images(text3), expected3)

    def test_extract_markdown_links(self):
        text = r"Here is a link: [link text](https://example.com)"
        expected = [("link text", "https://example.com")]
        self.assertEqual(extract_markdown_links(text), expected)

        text2 = r"Here are two links: [first](https://example.com/first) and [second](https://example.com/second)"
        expected2 = [("first", "https://example.com/first"), ("second", "https://example.com/second")]
        self.assertEqual(extract_markdown_links(text2), expected2)

        text3 = r"This is not a link: ![alt text](not_a_url)"
        expected3 = []
        self.assertEqual(extract_markdown_links(text3), expected3)