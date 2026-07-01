import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_init(self):
        node = HTMLNode(tag="p", value="Hello, world!")
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "Hello, world!")
        self.assertEqual(node.children, [])
        self.assertEqual(node.props, {})

    def test_props_to_html(self):
        node = HTMLNode(props={"href": "https://www.example.com"})
        self.assertEqual(node.props_to_html(), ' href="https://www.example.com"')
        node2 = HTMLNode(props={"class": "btn", "id": "submit"})
        self.assertEqual(node2.props_to_html(), ' class="btn" id="submit"')
        node3 = HTMLNode(props={"data-toggle": "modal", "data-target": "#myModal"})
        self.assertEqual(node3.props_to_html(), ' data-toggle="modal" data-target="#myModal"')

    def test_props_to_html_empty(self):
        node = HTMLNode(props={})
        self.assertEqual(node.props_to_html(), "")
    
    def test_props_to_html_multiple(self):
        node = HTMLNode(props={"class": "btn", "id": "submit"})
        self.assertEqual(node.props_to_html(), ' class="btn" id="submit"')
        node2 = HTMLNode(props={"data-toggle": "modal", "data-target": "#myModal"})
        self.assertEqual(node2.props_to_html(), ' data-toggle="modal" data-target="#myModal"')

if __name__ == "__main__":
    unittest.main()