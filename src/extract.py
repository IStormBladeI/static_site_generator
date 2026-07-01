import re

def extract_markdown_images(text: str) -> list[(str, str)]:
    image_pattern = r'!\[(.*?)\]\((.*?)\)'
    return re.findall(image_pattern, text)

def extract_markdown_links(text: str) -> list[(str, str)]:
    link_pattern = r'(?<!!)\[(.*?)\]\((.*?)\)'
    return re.findall(link_pattern, text)