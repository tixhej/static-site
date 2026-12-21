import re
import reprlib

from markdown_to_blocks import markdown_to_blocks
from block_to_block_type import block_to_block_type, BlockType
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import text_node_to_html_node, TextNode, TextType
from splitnodes import split_nodes_delimiter, split_nodes_image, split_nodes_link
from text_to_textnodes import text_to_textnodes

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    child_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            formatted_block = block.split(" ", 1)
            children = text_to_children(formatted_block[1])
            block_node = ParentNode(f"h{len(formatted_block[0])}", children)
        elif block_type == BlockType.PARAGRAPH:
            formatted_block = block.replace("\n", " ")
            children = text_to_children(formatted_block)
            block_node = ParentNode("p", children)
        elif block_type == BlockType.UNORDERED_LIST:
            split_lines = block.splitlines()
            list_nodes = []
            for line in split_lines:
                formatted_block = line.split(" ", 1)
                list_children = text_to_children(formatted_block[1])
                list_node = ParentNode(f"li", list_children)
                list_nodes.append(list_node)
            block_node = ParentNode("ul", list_nodes)
        elif block_type == BlockType.ORDERED_LIST:
            split_lines = block.splitlines()
            list_nodes = []
            for line in split_lines:
                formatted_block = re.split(r"\d+\. ", line, maxsplit=1)
                list_children = text_to_children(formatted_block[1])
                list_node = ParentNode(f"li", list_children)
                list_nodes.append(list_node)
            block_node = ParentNode("ol", list_nodes)
        
        elif block_type == BlockType.CODE:
            children = []
            formatted_block = block.split("```", 2)
            formatted_block[1] = formatted_block[1][1:]
            Code_Node = TextNode(formatted_block[1], TextType.CODE)
            Code_HTML = text_node_to_html_node(Code_Node)
            children.append(Code_HTML)
            block_node = ParentNode("pre", children)

        elif block_type == BlockType.QUOTE:
            quote_lines = []
            split_lines = block.splitlines()
            for line in split_lines:
                formatted_line = line.split(">", 1)
                formatted_line = formatted_line[1].strip()
                quote_lines.append(formatted_line)
            all_quotes = " ".join(quote_lines)
            children = text_to_children(all_quotes)
            block_node = ParentNode("blockquote", children)
        
        else:
            block_node = HTMLNode("div", block)
        
        child_nodes.append(block_node)
    root_node = ParentNode("div", child_nodes)  # Initialize root node
    return root_node

def text_to_children(text):
    child_nodes = []
    new_nodes = text_to_textnodes(text)
    for item in new_nodes:
        child_nodes.append(text_node_to_html_node(item))
    return child_nodes