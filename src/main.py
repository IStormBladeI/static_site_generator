from textnode import TextNode, TextType
from file_handler import del_directory_contents, copy_directory_contents, generate_pages_recursive

def main():
    del_directory_contents("public")
    copy_directory_contents("static", "public")
    generate_pages_recursive("content", "template.html", "public")

    node = TextNode("Hello, World!", TextType.PLAIN, "https://www.boot.dev")
    print(node)

main()