import unittest
from markdown import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node, text_to_children, extract_title
from textnode import TextNode, TextType
from parentnode import ParentNode
from leafnode import LeafNode

class TestMarkdownToBlocks(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(markdown_to_blocks(""), [])
        self.assertEqual(markdown_to_blocks("   "), [])

    def test_single_paragraph(self):
        self.assertEqual(markdown_to_blocks("Hello, world!"), ["Hello, world!"])
        self.assertEqual(markdown_to_blocks("   Hello, world!   "), ["Hello, world!"])
        self.assertEqual(markdown_to_blocks("Hello, world!\nThis is a test."), ["Hello, world!\nThis is a test."])
        self.assertEqual(markdown_to_blocks("Hello, world!\n\nThis is a test."), ["Hello, world!", "This is a test."])

    def test_multiple_paragraphs(self):
        input_text = "Hello, world!\n\nThis is a test."
        expected_output = ["Hello, world!", "This is a test."]
        self.assertEqual(markdown_to_blocks(input_text), expected_output)
        input_text2 = "Hello, world!\n\nThis is a test.\n\nAnother paragraph."
        expected_output2 = ["Hello, world!", "This is a test.", "Another paragraph."]
        self.assertEqual(markdown_to_blocks(input_text2), expected_output2)

    def test_headers(self):
        input_text = "# Header 1\n## Header 2\n\n### Header 3"
        expected_output = ["# Header 1\n## Header 2", "### Header 3"]
        self.assertEqual(markdown_to_blocks(input_text), expected_output)
        input_text2 = "# Header 1\n\n## Header 2\n\n### Header 3"
        expected_output2 = ["# Header 1", "## Header 2", "### Header 3"]
        self.assertEqual(markdown_to_blocks(input_text2), expected_output2)
        input_text3 = "# Header 1\n\n## Header 2\n### Header 3"
        expected_output3 = ["# Header 1", "## Header 2\n### Header 3"]
        self.assertEqual(markdown_to_blocks(input_text3), expected_output3)

    def test_lists(self):
        input_text = "- Item 1\n- Item 2\n- Item 3"
        expected_output = ["- Item 1\n- Item 2\n- Item 3"]
        self.assertEqual(markdown_to_blocks(input_text), expected_output)
        input_text2 = "- Item 1\n- Item 2\n\n- Item 3"
        expected_output2 = ["- Item 1\n- Item 2", "- Item 3"]
        self.assertEqual(markdown_to_blocks(input_text2), expected_output2)
        input_text3 = "- Item 1\n- Item 2\n\n- Item 3\n- Item 4"
        expected_output3 = ["- Item 1\n- Item 2", "- Item 3\n- Item 4"]
        self.assertEqual(markdown_to_blocks(input_text3), expected_output3)

    def test_mixed_content(self):
        input_text = "# Header\n\nParagraph text.\n\n- List item 1\n- List item 2"
        expected_output = ["# Header", "Paragraph text.", "- List item 1\n- List item 2"]
        self.assertEqual(markdown_to_blocks(input_text), expected_output)
        input_text2 = "Paragraph text.\n\n# Header\n\n- List item 1\n- List item 2"
        expected_output2 = ["Paragraph text.", "# Header", "- List item 1\n- List item 2"]
        self.assertEqual(markdown_to_blocks(input_text2), expected_output2)
        input_text3 = "- List item 1\n- List item 2\n\nParagraph text.\n\n# Header"
        expected_output3 = ["- List item 1\n- List item 2", "Paragraph text.", "# Header"]
        self.assertEqual(markdown_to_blocks(input_text3), expected_output3)

    def test_block_to_block_type(self):
        self.assertEqual(block_to_block_type("# Header"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("## Header"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### Header"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("```code block```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("> Quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("- Unordered list item\n- Unordered list item"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("* Unordered list item\n* Unordered list item"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("1. Ordered list item"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("1. Ordered list item\n2. Ordered list item\n3. Ordered list item"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("2. Ordered list item"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("Regular paragraph text."), BlockType.PARAGRAPH)

    def test_text_to_children(self):
        # Test with a simple paragraph
        text = "This is a simple paragraph."
        block_type = BlockType.PARAGRAPH
        children = text_to_children(text, block_type)
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "p")
        self.assertEqual(children[0].value, "This is a simple paragraph.")
        self.assertEqual(children[0].children, [])

        # Test with a heading
        text = "# This is a heading"
        block_type = BlockType.HEADING
        children = text_to_children(text, block_type)
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "h1")
        self.assertEqual(children[0].value, "This is a heading")
        self.assertEqual(children[0].children, [])

        text = "## This is a heading2 with **bold** text"
        block_type = BlockType.HEADING
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a heading2 with ", props={}),
            LeafNode(tag="b", value="bold", props={}),
            LeafNode(tag=None, value=" text", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "h2")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)
        
        text = "### This is a heading3 with _italic_ text"
        block_type = BlockType.HEADING
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a heading3 with ", props={}),
            LeafNode(tag="i", value="italic", props={}),
            LeafNode(tag=None, value=" text", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "h3")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)
        
        text = "#### This is a heading4 with `code` text"
        block_type = BlockType.HEADING
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a heading4 with ", props={}),
            LeafNode(tag="code", value="code", props={}),
            LeafNode(tag=None, value=" text", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "h4")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)
        
        text = "##### This is a heading5 with a [link](https://example.com)"
        block_type = BlockType.HEADING
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a heading5 with a ", props={}),
            LeafNode(tag="a", value="link", props={"href": "https://example.com"})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "h5")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)

        text = "###### This is a heading6 with an ![image](https://example.com/image.png)"
        block_type = BlockType.HEADING
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a heading6 with an ", props={}),
            LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "h6")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)

        text = "# This is a heading with **bold** text"
        block_type = BlockType.HEADING
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a heading with ", props={}),
            LeafNode(tag="b", value="bold", props={}),
            LeafNode(tag=None, value=" text", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "h1")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)


        text = "This is a **bold** text."
        block_type = BlockType.PARAGRAPH
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a ", props={}),
            LeafNode(tag="b", value="bold", props={}),
            LeafNode(tag=None, value=" text.", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "p")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        self.assertEqual(len(children[0].children), len(expected_children))
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)

        text = "This is an _italic_ text."
        block_type = BlockType.PARAGRAPH
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is an ", props={}),
            LeafNode(tag="i", value="italic", props={}),
            LeafNode(tag=None, value=" text.", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "p")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        self.assertEqual(len(children[0].children), len(expected_children))
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)
        
        text = "This is a [link](https://example.com)."
        block_type = BlockType.PARAGRAPH
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a ", props={}),
            LeafNode(tag="a", value="link", props={"href": "https://example.com"}),
            LeafNode(tag=None, value=".", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "p")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        self.assertEqual(len(children[0].children), len(expected_children))
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)

        text = "This is an ![image](https://example.com/image.png)."
        block_type = BlockType.PARAGRAPH
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is an ", props={}),
            LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"}),
            LeafNode(tag=None, value=".", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "p")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        self.assertEqual(len(children[0].children), len(expected_children))
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)
        
        text = "This is a **bold** and _italic_ text with a [link](https://example.com) and an ![image](https://example.com/image.png)."
        block_type = BlockType.PARAGRAPH
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a ", props={}),
            LeafNode(tag="b", value="bold", props={}),
            LeafNode(tag=None, value=" and ", props={}),
            LeafNode(tag="i", value="italic", props={}),
            LeafNode(tag=None, value=" text with a ", props={}),
            LeafNode(tag="a", value="link", props={"href": "https://example.com"}),
            LeafNode(tag=None, value=" and an ", props={}),
            LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"}),
            LeafNode(tag=None, value=".", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "p")
        self.assertEqual(children[0].value, None)
        self.assertEqual(children[0].props, {})
        self.assertEqual(len(children[0].children), len(expected_children))
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)

        text = "this is a paragraph with `inline code` and **bold** text."
        block_type = BlockType.PARAGRAPH
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="this is a paragraph with ", props={}),
            LeafNode(tag="code", value="inline code", props={}),
            LeafNode(tag=None, value=" and ", props={}),
            LeafNode(tag="b", value="bold", props={}),
            LeafNode(tag=None, value=" text.", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "p")
        self.assertEqual(children[0].value, None)
        self.assertEqual(len(children[0].children), len(expected_children))
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)

        text = "> This is a quote."
        block_type = BlockType.QUOTE
        children = text_to_children(text, block_type)
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "blockquote")
        self.assertEqual(children[0].value, "This is a quote.")

        text = "> This is a quote with **bold** text."
        block_type = BlockType.QUOTE
        children = text_to_children(text, block_type)
        expected_children = [
            LeafNode(tag=None, value="This is a quote with ", props={}),
            LeafNode(tag="b", value="bold", props={}),
            LeafNode(tag=None, value=" text.", props={})
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "blockquote")
        self.assertEqual(children[0].value, None)
        self.assertEqual(len(children[0].children), len(expected_children))
        for i in range(len(expected_children)):
            self.assertEqual(children[0].children[i].tag, expected_children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[i].value)
            self.assertEqual(children[0].children[i].props, expected_children[i].props)
        
        text = "- Item 1\n- Item 2\n- Item 3"
        block_type = BlockType.UNORDERED_LIST
        children = text_to_children(text, block_type)
        expected_children = [
            ParentNode(tag="ul", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 2", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 3", props={})])
            ])
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "ul")
        self.assertEqual(children[0].value, None)
        self.assertEqual(len(children[0].children), len(expected_children[0].children))
        for i in range(len(expected_children[0].children)):
            self.assertEqual(children[0].children[i].tag, expected_children[0].children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[0].children[i].value)
            self.assertEqual(len(children[0].children[i].children), len(expected_children[0].children[i].children))
            for j in range(len(expected_children[0].children[i].children)):
                self.assertEqual(children[0].children[i].children[j].tag, expected_children[0].children[i].children[j].tag)
                self.assertEqual(children[0].children[i].children[j].value, expected_children[0].children[i].children[j].value)
                self.assertEqual(children[0].children[i].children[j].props, expected_children[0].children[i].children[j].props)

        text = "1. Item 1\n2. Item 2\n3. Item 3"
        block_type = BlockType.ORDERED_LIST
        children = text_to_children(text, block_type)
        expected_children = [
            ParentNode(tag="ol", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 2", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 3", props={})])
            ])
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "ol")
        self.assertEqual(children[0].value, None)
        self.assertEqual(len(children[0].children), len(expected_children[0].children))
        for i in range(len(expected_children[0].children)):
            self.assertEqual(children[0].children[i].tag, expected_children[0].children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[0].children[i].value)
            self.assertEqual(len(children[0].children[i].children), len(expected_children[0].children[i].children))
            for j in range(len(expected_children[0].children[i].children)):
                self.assertEqual(children[0].children[i].children[j].tag, expected_children[0].children[i].children[j].tag)
                self.assertEqual(children[0].children[i].children[j].value, expected_children[0].children[i].children[j].value)
                self.assertEqual(children[0].children[i].children[j].props, expected_children[0].children[i].children[j].props)
        
        text = "1. Item with **bold** text\n2. Item with _italic_ text\n3. Item with a [link](https://example.com)"
        block_type = BlockType.ORDERED_LIST
        children = text_to_children(text, block_type)
        expected_children = [
            ParentNode(tag="ol", children=[
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with ", props={}),
                    LeafNode(tag="b", value="bold", props={}),
                    LeafNode(tag=None, value=" text", props={})
                ]),
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with ", props={}),
                    LeafNode(tag="i", value="italic", props={}),
                    LeafNode(tag=None, value=" text", props={})
                ]),
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with a ", props={}),
                    LeafNode(tag="a", value="link", props={"href": "https://example.com"})
                ])
            ])
        ]
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0].tag, "ol")
        self.assertEqual(children[0].value, None)
        self.assertEqual(len(children[0].children), len(expected_children[0].children))
        for i in range(len(expected_children[0].children)):
            self.assertEqual(children[0].children[i].tag, expected_children[0].children[i].tag)
            self.assertEqual(children[0].children[i].value, expected_children[0].children[i].value)
            self.assertEqual(len(children[0].children[i].children), len(expected_children[0].children[i].children))
            for j in range(len(expected_children[0].children[i].children)):
                self.assertEqual(children[0].children[i].children[j].tag, expected_children[0].children[i].children[j].tag)
                self.assertEqual(children[0].children[i].children[j].value, expected_children[0].children[i].children[j].value)
                self.assertEqual(children[0].children[i].children[j].props, expected_children[0].children[i].children[j].props)
        
    def test_markdown_to_html_node(self):
        text = "This is a **bold** text."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text.", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "# This is a heading with **bold** text"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="h1", children=[
                LeafNode(tag=None, value="This is a heading with ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "1. Item with **bold** text\n2. Item with _italic_ text\n3. Item with a [link](https://example.com)"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="ol", children=[
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with ", props={}),
                    LeafNode(tag="b", value="bold", props={}),
                    LeafNode(tag=None, value=" text", props={})
                ]),
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with ", props={}),
                    LeafNode(tag="i", value="italic", props={}),
                    LeafNode(tag=None, value=" text", props={})
                ]),
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with a ", props={}),
                    LeafNode(tag="a", value="link", props={"href": "https://example.com"})
                ])
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(len(html_node.children[i].children), len(expected_html_node.children[i].children))
            for j in range(len(expected_html_node.children[i].children)):
                self.assertEqual(html_node.children[i].children[j].tag, expected_html_node.children[i].children[j].tag)
                self.assertEqual(html_node.children[i].children[j].value, expected_html_node.children[i].children[j].value)
                self.assertEqual(html_node.children[i].children[j].props, expected_html_node.children[i].children[j].props)
        
        text = "> This is a quote with **bold** text."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="blockquote", children=[
                LeafNode(tag=None, value="This is a quote with ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text.", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)

        text = "This is a paragraph with `inline code` and **bold** text."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a paragraph with ", props={}),
                LeafNode(tag="code", value="inline code", props={}),
                LeafNode(tag=None, value=" and ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text.", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)

        text = "This is a paragraph with an ![image](https://example.com/image.png)."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a paragraph with an ", props={}),
                LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"}),
                LeafNode(tag=None, value=".", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "This is a paragraph with a [link](https://example.com) and an ![image](https://example.com/image.png)."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a paragraph with a ", props={}),
                LeafNode(tag="a", value="link", props={"href": "https://example.com"}),
                LeafNode(tag=None, value=" and an ", props={}),
                LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"}),
                LeafNode(tag=None, value=".", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "- Item 1\n- Item 2\n- Item 3"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="ul", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 2", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 3", props={})])
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "1. Item 1\n2. Item 2\n3. Item 3"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="ol", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 2", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 3", props={})])
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "1. Item with **bold** text\n2. Item with _italic_ text\n3. Item with a [link](https://example.com)"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="ol", children=[
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with ", props={}),
                    LeafNode(tag="b", value="bold", props={}),
                    LeafNode(tag=None, value=" text", props={})
                ]),
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with ", props={}),
                    LeafNode(tag="i", value="italic", props={}),
                    LeafNode(tag=None, value=" text", props={})
                ]),
                ParentNode(tag="li", children=[
                    LeafNode(tag=None, value="Item with a ", props={}),
                    LeafNode(tag="a", value="link", props={"href": "https://example.com"})
                ])
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(len(html_node.children[i].children), len(expected_html_node.children[i].children))
            for j in range(len(expected_html_node.children[i].children)):
                self.assertEqual(html_node.children[i].children[j].tag, expected_html_node.children[i].children[j].tag)
                self.assertEqual(html_node.children[i].children[j].value, expected_html_node.children[i].children[j].value)
                self.assertEqual(html_node.children[i].children[j].props, expected_html_node.children[i].children[j].props)
    
    def test_markdown_to_html_multiblock(self):
        text = "# Header 1\n\nThis is a paragraph with **bold** text.\n\n- Item 1\n- Item 2\n- Item 3"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            LeafNode(tag="h1", value="Header 1", props={}),
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a paragraph with ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text.", props={})
            ]),
            ParentNode(tag="ul", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 2", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Item 3", props={})])
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)


        text = "Paragraph text.\n\n# Header\n\n- List item 1\n- List item 2"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            LeafNode(tag="p", value="Paragraph text.", props={}),
            LeafNode(tag="h1", value="Header", props={}),
            ParentNode(tag="ul", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="List item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="List item 2", props={})])
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)

        text = "Paragraph text.\n\nAnd another paragraph.\n\n```a Code Block```\n\n"
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            LeafNode(tag="p", value="Paragraph text.", props={}),
            LeafNode(tag="p", value="And another paragraph.", props={}),
            ParentNode(tag="pre", children=[LeafNode(tag="code", value="a Code Block", props={})])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "Paragraph text.\n\n#and a heading.\n\n```a Code Block```\n\n- List item 1\n- List item 2\n\n1. Ordered list item 1\n2. Ordered list item 2\n\n> A quote."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            LeafNode(tag="p", value="Paragraph text.", props={}),
            LeafNode(tag="h1", value="and a heading.", props={}),
            ParentNode(tag="pre", children=[LeafNode(tag="code", value="a Code Block", props={})]),
            ParentNode(tag="ul", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="List item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="List item 2", props={})])
            ]),
            ParentNode(tag="ol", children=[
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Ordered list item 1", props={})]),
                ParentNode(tag="li", children=[LeafNode(tag=None, value="Ordered list item 2", props={})])
            ]),
            LeafNode(tag="blockquote", value="A quote.", props={})
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
    def test_markdown_to_html_edge_cases(self):
        text = ""
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "This is a paragraph with **bold** text and an ![image](https://example.com/image.png) and a [link](https://example.com)."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a paragraph with ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text and an ", props={}),
                LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"}),
                LeafNode(tag=None, value=" and a ", props={}),
                LeafNode(tag="a", value="link", props={"href": "https://example.com"}),
                LeafNode(tag=None, value=".", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "This is a paragraph with **bold** text and an ![image](https://example.com/image.png) and a [link](https://example.com) and `inline code`."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a paragraph with ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text and an ", props={}),
                LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"}),
                LeafNode(tag=None, value=" and a ", props={}),
                LeafNode(tag="a", value="link", props={"href": "https://example.com"}),
                LeafNode(tag=None, value=" and ", props={}),
                LeafNode(tag="code", value="inline code", props={}),
                LeafNode(tag=None, value=".", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
        
        text = "This is a paragraph with **bold** text and an ![image](https://example.com/image.png) and a [link](https://example.com) and `inline code` and a > quote."
        html_node = markdown_to_html_node(text)
        expected_html_node = ParentNode(tag="div", children=[
            ParentNode(tag="p", children=[
                LeafNode(tag=None, value="This is a paragraph with ", props={}),
                LeafNode(tag="b", value="bold", props={}),
                LeafNode(tag=None, value=" text and an ", props={}),
                LeafNode(tag="img", value=None, props={"src": "https://example.com/image.png", "alt": "image"}),
                LeafNode(tag=None, value=" and a ", props={}),
                LeafNode(tag="a", value="link", props={"href": "https://example.com"}),
                LeafNode(tag=None, value=" and ", props={}),
                LeafNode(tag="code", value="inline code", props={}),
                LeafNode(tag=None, value=" and a ", props={}),
                LeafNode(tag="blockquote", value="quote", props={}),
                LeafNode(tag=None, value=".", props={})
            ])
        ])
        self.assertEqual(html_node.tag, expected_html_node.tag)
        self.assertEqual(html_node.value, expected_html_node.value)
        self.assertEqual(len(html_node.children), len(expected_html_node.children))
        for i in range(len(expected_html_node.children)):
            self.assertEqual(html_node.children[i].tag, expected_html_node.children[i].tag)
            self.assertEqual(html_node.children[i].value, expected_html_node.children[i].value)
            self.assertEqual(html_node.children[i].props, expected_html_node.children[i].props)
    
    def test_markdown_to_html_string(self):
        text = "This is a paragraph with **bold** text."
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><p>This is a paragraph with <b>bold</b> text.</p></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "# Header 1\n\nThis is a paragraph with **bold** text.\n\n- Item 1\n- Item 2\n- Item 3"
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><h1>Header 1</h1><p>This is a paragraph with <b>bold</b> text.</p><ul><li>Item 1</li><li>Item 2</li><li>Item 3</li></ul></div>'
        self.assertEqual(html_string, expected_html_string) 

        text = "1. Item with **bold** text\n2. Item with _italic_ text\n3. Item with a [link](https://example.com)"
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><ol><li>Item with <b>bold</b> text</li><li>Item with <i>italic</i> text</li><li>Item with a <a href="https://example.com">link</a></li></ol></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "> This is a quote with **bold** text."
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><blockquote>This is a quote with <b>bold</b> text.</blockquote></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "This is a paragraph with `inline code` and **bold** text."
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><p>This is a paragraph with <code>inline code</code> and <b>bold</b> text.</p></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "This is a paragraph with an ![image](https://example.com/image.png)."
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><p>This is a paragraph with an <img src="https://example.com/image.png" alt="image"/>.</p></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "This is a paragraph with a [link](https://example.com) and an ![image](https://example.com/image.png)."
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><p>This is a paragraph with a <a href="https://example.com">link</a> and an <img src="https://example.com/image.png" alt="image"/>.</p></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "```this is a code block```"
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><pre><code>this is a code block</code></pre></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "- Item 1\n- Item 2\n- Item 3"
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><ul><li>Item 1</li><li>Item 2</li><li>Item 3</li></ul></div>'
        self.assertEqual(html_string, expected_html_string)

        text = "```\nThis is a code block\nwith multiple lines.\nAnd it should be preserved as is.\nAlso **bold** and _italic_ text should not be parsed inside code blocks.\n```"
        html_node = markdown_to_html_node(text)
        html_string = html_node.to_html()
        expected_html_string = '<div><pre><code>This is a code block\nwith multiple lines.\nAnd it should be preserved as is.\nAlso **bold** and _italic_ text should not be parsed inside code blocks.</code></pre></div>'
        self.assertEqual(html_string, expected_html_string)

        text = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(text)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

        text = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(text)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

        text = """
This is **bolded** paragraph
text in a p
tag here
This is another paragraph with _italic_ text and `code` here

- list item 1
- list item 2

1. ordered item 1
2. ordered item 2

"""
        node = markdown_to_html_node(text)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here This is another paragraph with <i>italic</i> text and <code>code</code> here</p><ul><li>list item 1</li><li>list item 2</li></ul><ol><li>ordered item 1</li><li>ordered item 2</li></ol></div>",
        )

    def test_extract_title(self):
        text = "# This is a heading"
        title = extract_title(text)
        self.assertEqual(title, "This is a heading")

        text = "This is a paragraph with **bold** text."
        self.assertRaises(ValueError, extract_title, text)

        text = "This is a paragraph with **bold** text.\n\n# This is a heading"
        title = extract_title(text)
        self.assertEqual(title, "This is a heading")

        text = "This is a paragraph with **bold** text.\n\n# This is a heading\n\nThis is another paragraph."
        title = extract_title(text)
        self.assertEqual(title, "This is a heading")

        text = "## This is a heading"
        title = extract_title(text)
        self.assertEqual(title, "This is a heading")