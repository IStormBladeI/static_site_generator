from textnode import TextNode, TextType
from file_handler import del_directory_contents, copy_directory_contents, generate_pages_recursive
import sys

def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    del_directory_contents("docs")
    copy_directory_contents("static", "docs")
    generate_pages_recursive(basepath, "content", "template.html", "docs")

main()