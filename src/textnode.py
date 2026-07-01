from enum import Enum
import re
from leafnode import LeafNode
from extract import extract_markdown_images, extract_markdown_links

class TextType(Enum):
    PLAIN = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if self.text != other.text:
            return False
        if self.text_type != other.text_type:
            return False
        if self.url != other.url:
            return False
        return True

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
    
    def text_node_to_html_node(text_node: TextNode) -> LeafNode:
        if text_node.text_type == TextType.PLAIN:
            return LeafNode(tag=None, value=text_node.text)
        elif text_node.text_type == TextType.BOLD:
            return LeafNode(tag="b", value=text_node.text)
        elif text_node.text_type == TextType.ITALIC:
            return LeafNode(tag="i", value=text_node.text)
        elif text_node.text_type == TextType.CODE:
            return LeafNode(tag="code", value=text_node.text)
        elif text_node.text_type == TextType.LINK:
            return LeafNode(tag="a", value=text_node.text, props={"href": text_node.url})
        elif text_node.text_type == TextType.IMAGE:
            return LeafNode(tag="img", value=None, props={"src": text_node.url, "alt": text_node.text})
        else:
            raise ValueError(f"Unsupported text type: {text_node.text_type}")
    
def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN:
            new_nodes.append(old_node)
            continue
        if old_node.text_type == TextType.PLAIN:
            parts = old_node.text.split(delimiter)
            if len(parts) % 2 == 0:
                raise Exception("no closing delimiter found")
            
            for i, part in enumerate(parts):
                if part:
                    if i % 2 == 0:
                        new_nodes.append(TextNode(part, TextType.PLAIN))
                    else:
                        new_nodes.append(TextNode(part, text_type))
            
    return new_nodes

def split_nodes_links(old_nodes: list[TextNode], is_link: bool) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.PLAIN:
            new_nodes.append(old_node)
            continue
        if old_node.text_type == TextType.PLAIN:
            if is_link:
                contents = extract_markdown_links(old_node.text)
            else:
                contents = extract_markdown_images(old_node.text)
            if not contents:
                new_nodes.append(old_node)
                continue
            
            complete_links = []
            for content in contents:
                if is_link:
                    complete_links.append(f"[{content[0]}]({content[1]})")
                else:
                    complete_links.append(f"![{content[0]}]({content[1]})")

            parts = re.split('|'.join(map(re.escape, complete_links)), old_node.text)
            for i, part in enumerate(parts):
                if i > 0:
                    if is_link:
                        new_nodes.append(TextNode(contents[i-1][0], TextType.LINK, contents[i-1][1]))
                    else:
                        new_nodes.append(TextNode(contents[i-1][0], TextType.IMAGE, contents[i-1][1]))
                if part:
                    new_nodes.append(TextNode(part, TextType.PLAIN))
    return new_nodes

def text_to_text_nodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.PLAIN)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_links(nodes, True)
    nodes = split_nodes_links(nodes, False)
    return nodes
