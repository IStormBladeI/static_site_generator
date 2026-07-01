import unittest
from parentnode import ParentNode
from leafnode import LeafNode

class TestParentNode(unittest.TestCase):
    def test_to_html(self):
        child1 = ParentNode("li", [LeafNode("span", "Item 1")], props={"class": "list-item"})
        child2 = ParentNode("li", [LeafNode("span", "Item 2")], props={"class": "list-item"})
        parent = ParentNode("ul", [child1, child2], props={"class": "list"})
        self.assertEqual(parent.to_html(), '<ul class="list"><li class="list-item"><span>Item 1</span></li><li class="list-item"><span>Item 2</span></li></ul>')
        
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")
    

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
        grandchild_node2 = LeafNode("i", "grandchild2")
        grandchild_node3 = LeafNode("u", "grandchild3")
        child_node2 = ParentNode("p", [grandchild_node2, grandchild_node3])
        grandchild_node4 = LeafNode("em", "grandchild4")
        child_node3 = ParentNode("h1", [grandchild_node4])
        parent_node2 = ParentNode("section", [child_node2, child_node3])
        self.assertEqual(
            parent_node2.to_html(),
            "<section><p><i>grandchild2</i><u>grandchild3</u></p><h1><em>grandchild4</em></h1></section>",
        )