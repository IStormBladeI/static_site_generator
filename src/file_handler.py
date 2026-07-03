import os
import shutil
from markdown import markdown_to_html_node, extract_title

def del_directory_contents(directory):
    """
    Deletes all files and subdirectories in the specified directory.
    """
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                print(f"Deleting file: {file_path}")
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                print(f"Deleting directory: {file_path}")
                shutil.rmtree(file_path)
        except Exception as e:
            print(f'Failed to delete {file_path}. Reason: {e}')

def copy_directory_contents(src, dst):
    """
    Copies all files and subdirectories from the source directory to the destination directory.
    """
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(dst, item)
        print(f"Copying {item} from {src} to {dst}")
        if os.path.isdir(s):
            os.mkdir(d)
            copy_directory_contents(s, d)
        else:
            shutil.copy2(s, d)

def generate_page(basepath, from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    markdown_content = ""
    with open(from_path, 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
    template_content = ""
    with open(template_path, 'r', encoding='utf-8') as f:
        template_content = f.read()
    
    html_node = markdown_to_html_node(markdown_content)
    html_string = html_node.to_html()
    title = extract_title(markdown_content)
    
    final_html = template_content.replace("{{ Content }}", html_string).replace("{{ Title }}", title).replace('href="/', 'href="{basepath}').replace('src="/', 'src="{basepath}')
    if not os.path.exists(os.path.dirname(dest_path)):
        os.makedirs(os.path.dirname(dest_path))
    with open(dest_path, 'w', encoding='utf-8') as f:
        f.write(final_html)

def get_file_paths(directory: str) -> list[str]:
    """
    Recursively returns all file paths in the given directory, including files in subdirectories.
    """
    file_paths: list[str] = []
    for entry in os.listdir(directory):
        path = os.path.join(directory, entry)
        if os.path.isdir(path):
            file_paths.extend(get_file_paths(path))
        else:
            file_paths.append(path)
    return file_paths

def generate_pages_recursive(basepath, dir_content, template_path, dest_dir):
    for entry in os.listdir(dir_content):
        content_path = os.path.join(dir_content, entry)
        dest_path = os.path.join(dest_dir, entry)
        if os.path.isdir(content_path):
            generate_pages_recursive(basepath, content_path, template_path, dest_path)
        else:
            generate_page(basepath, content_path, template_path, dest_path.replace(".md", ".html"))
