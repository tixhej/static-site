import re

def extract_markdown_images(text) -> list:
    image_list = []
    image_list.extend(re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text))
    return image_list

def extract_markdown_links(text) -> list:
    link_list = []
    link_list.extend(re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text))
    return link_list
   