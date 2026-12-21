import re
import os
from pathlib import Path
from markdown_to_html_node import markdown_to_html_node
from htmlnode import HTMLNode

def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("#") and not line.startswith("##") and not line.startswith("###") and not line.startswith("####") and not line.startswith("#####"):
            formatted_lines = line.split("#", 1)
            html_title_raw = formatted_lines[1]
            html_title = html_title_raw.strip()
            print(f"{html_title}")
            return html_title

    raise Exception("No h1 available in markdown")

def generate_page(from_path: str, template_path: str, dest_path: str, basepath):
    with open(from_path, encoding="utf-8") as file:
        markdown = file.read()
    with open(template_path, encoding="utf-8") as file:
        template_file = file.read()
    html_string = markdown_to_html_node(markdown).to_html()
    page_title = extract_title(markdown)
    
    with open(template_path, encoding="utf-8") as file:
        file_content = file.read()
        replaced_content = file_content.replace("{{ Content }}", html_string)
        replaced_content_title = replaced_content.replace("{{ Title }}", page_title)
        replaced_content_title_links = replaced_content_title.replace('href="/', f'href="{basepath}')
        replaced_content_title_src_links = replaced_content_title_links.replace('src="/', f'src="{basepath}')                                                              

    if os.path.dirname(dest_path):
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as page_file:
            page_file.write(replaced_content_title_src_links)

    print(f"Generating content from {from_path} to {dest_path} using {template_path}")

def generate_pages_recursive(
    dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str
) -> None:
    for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)
        dest_path = os.path.join(dest_dir_path, filename)
        if os.path.isfile(from_path):
            if filename[-3:] == ".md":
                dest_path = Path(dest_path).with_suffix(".html")
                generate_page(from_path, template_path, dest_path, basepath)
            else:
                continue
        else:
            generate_pages_recursive(from_path, template_path, dest_path, basepath)
    


