from textnode import TextNode, TextType

def main():
    node = TextNode("Hello, World!", TextType.PLAIN, "https://www.boot.dev")
    print(node)

main()