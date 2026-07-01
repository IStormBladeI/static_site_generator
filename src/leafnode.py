from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, props=props)
        self.children = []

    def to_html(self):
        if self.value is None and self.tag != "img":
            raise ValueError("LeafNode value cannot be None")
        if self.tag is None or self.tag == "":
            return self.value
        props_str = self.props_to_html()
        if self.tag == "img":
            return f"<{self.tag}{props_str}/>"
        return f"<{self.tag}{props_str}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode(tag={self.tag}, value={self.value}, props={self.props})"
