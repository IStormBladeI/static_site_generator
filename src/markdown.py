from enum import Enum
from htmlnode import HTMLNode
from parentnode import ParentNode
from leafnode import LeafNode
from textnode import TextNode, TextType, split_nodes_delimiter, split_nodes_links, text_to_text_nodes

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown):
    blocks = []
    lines = markdown.split('\n\n')
    for line in lines:
        if line.strip():
            blocks.append(line.strip())
    return blocks

def block_to_block_type(block):
    if block.startswith("#"):
        return BlockType.HEADING
    elif block.startswith("```"):
        return BlockType.CODE
    elif block.startswith(">"):
        return BlockType.QUOTE
    elif block.startswith("- ") or block.startswith("* "):
        return BlockType.UNORDERED_LIST
    elif block[0].isdigit() and block[1:3] == ". ":
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH
    
def markdown_to_html_node(markdown) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.CODE:
            code_content = block[3:-3].strip()  # Remove the ``` markers
            html_nodes.append(ParentNode(tag="pre", children=[LeafNode(tag="code", value=code_content)]))
        else:
            html_nodes.extend(text_to_children(block, block_type))

        
    html_node = ParentNode(tag="div", children=html_nodes)
    return html_node

def text_to_children(text: str, block_type: BlockType) -> list[HTMLNode]:
    html_nodes = []
    text_nodes = text_to_text_nodes(text)
    parent_tag = block_type_to_tag(text, block_type)

    if parent_tag.startswith("h"):
        text_nodes[0].text = text_nodes[0].text.lstrip("#").lstrip()
    elif parent_tag == "blockquote":
        text_nodes[0].text = text_nodes[0].text.lstrip(">").lstrip()
    elif parent_tag == "ul" or parent_tag == "ol":
        return [handle_list_nodes(TextNode(text, TextType.PLAIN), parent_tag)]

    if len(text_nodes) == 1:
        text_node = text_nodes[0]
        if parent_tag == "ul" or parent_tag == "ol":
            return [handle_list_nodes(text_node, parent_tag)]
        if text_node.text_type == TextType.PLAIN:
            return [LeafNode(tag=parent_tag, value=text_node.text)]
        return [ParentNode(tag=parent_tag, children=[text_node.text_node_to_html_node()])]

    children = []
    for text_node in text_nodes:
        if text_node.text:
            if text_node.text_type == TextType.PLAIN and "\n" in text_node.text:
                text_node.text = text_node.text.replace("\n", " ")
            children.append(text_node.text_node_to_html_node())

    return [ParentNode(tag=parent_tag, children=children)]
        
def block_type_to_tag(text: str, block_type: BlockType) -> str:
    match block_type:
        case BlockType.HEADING:
            return f"h{text[:6].count('#')}"
        case BlockType.CODE:
            return "pre"
        case BlockType.QUOTE:
            return "blockquote"
        case BlockType.UNORDERED_LIST:
            return "ul"
        case BlockType.ORDERED_LIST:
            return "ol"
        case BlockType.PARAGRAPH:
            return "p"
        case _:
            raise ValueError(f"Unsupported block type: {block_type}")

def text_type_to_tag(text_type: TextType) -> str:
    match text_type:
        case TextType.PLAIN:
            return "p"
        case TextType.BOLD:
            return "b"
        case TextType.ITALIC:
            return "i"
        case TextType.CODE:
            return "code"
        case TextType.LINK:
            return "a"
        case TextType.IMAGE:
            return "img"
        case _:
            raise ValueError(f"Unsupported text type: {text_type}")

def handle_list_nodes(text_node: TextNode, tag:str) -> ParentNode:
    list_items = text_node.text.split("\n")
    item_nodes = []
    for item in list_items:
        item = item.lstrip("-*0123456789.").lstrip()
        item_nodes.append(handle_list_node_items(item, tag))
    return ParentNode(tag=tag, children=item_nodes)

def handle_list_node_items(item_node_text: str, tag:str) -> ParentNode:
    item_nodes = text_to_text_nodes(item_node_text)

    if len(item_nodes) == 1:
        return ParentNode(tag="li", children=[item_nodes[0].text_node_to_html_node()])
    
    children = []
    for node in item_nodes:
        if node.text:
            children.append(node.text_node_to_html_node())
    list_item_node = ParentNode(tag="li", children=children)
    return list_item_node

def extract_title(markdown: str) -> str:
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        if block.startswith("#"):
            return block.lstrip("#").strip()
    raise ValueError("No title found in the markdown text.")

'''
def main():
    text = "```\nThis is a code block\nwith multiple lines.\nAnd it should be preserved as is.\nAlso **bold** and _italic_ text should not be parsed inside code blocks.\n```"
    html_node = markdown_to_html_node(text)
    html_string = html_node.to_html()
    expected_html_string = '<div><pre><code>This is a code block\nwith multiple lines.\nAnd it should be preserved as is.\nAlso **bold** and _italic_ text should not be parsed inside code blocks.</code></pre></div>'

    print(html_string)
    print("\n")
    print(expected_html_string)

main()
#'''