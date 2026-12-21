import os
import shutil
from textnode import TextNode
from textnode import TextType
from gencontent import generate_page, extract_title, generate_pages_recursive

def main():
    if os.path.exists("./public"):
        shutil.rmtree("./public")
        print(f"deleted the existing public folder")
    copy_static_to_public("./static", "./public")
    generate_pages_recursive("./content", "template.html", "./public")

def copy_static_to_public(static_path, public_path):
    if not os.path.exists(public_path):
        os.mkdir(public_path)
        print(f"created a new folder at {public_path}")
    for name in os.listdir(static_path):
        full_path = os.path.join(static_path, name)
        if os.path.isfile(full_path):
            shutil.copy(full_path, public_path)
            print(f"copied file from {full_path} to {public_path}")
        else:
            sub_public_directory = os.path.join(public_path, name)
            copy_static_to_public(full_path, sub_public_directory) # handle a subfolder by calling this same function
    
if __name__ == "__main__":
    main()
