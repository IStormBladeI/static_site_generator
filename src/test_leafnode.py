import unittest
from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_to_html(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        node2 = LeafNode("span", "Inline text")
        self.assertEqual(node2.to_html(), "<span>Inline text</span>")
        node3 = LeafNode("div", "Block element")
        self.assertEqual(node3.to_html(), "<div>Block element</div>")

    def test_to_html_with_props(self):
        node = LeafNode("a", "Click me!", props={"href": "https://example.com"})
        self.assertEqual(node.to_html(), '<a href="https://example.com">Click me!</a>')
        node2 = LeafNode("button", "Submit", props={"class": "btn btn-primary", "type": "submit"})
        self.assertEqual(node2.to_html(), '<button class="btn btn-primary" type="submit">Submit</button>')
        node3 = LeafNode("img", None, props={"src": "image.jpg", "alt": "An image"})
        self.assertEqual(node3.to_html(), '<img src="image.jpg" alt="An image"/>')

    def test_to_html_no_tag(self):
        node = LeafNode(None, "Just text")
        self.assertEqual(node.to_html(), "Just text")
        node2 = LeafNode("", "Empty tag")
        self.assertEqual(node2.to_html(), "Empty tag")
        node3 = LeafNode("p", "")
        self.assertEqual(node3.to_html(), "<p></p>")

    def test_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()
        node2 = LeafNode("span", None)
        with self.assertRaises(ValueError):
            node2.to_html()
        node3 = LeafNode("div", None)
        with self.assertRaises(ValueError):
            node3.to_html()