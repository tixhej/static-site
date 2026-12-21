from textnode import TextNode, TextType
from splitnodes import split_nodes_delimiter, split_nodes_image, split_nodes_link

def text_to_textnodes(text: str) -> list[TextNode]:
    convert_node =TextNode(text, TextType.TEXT)
    node_list = split_nodes_link(split_nodes_image(split_nodes_delimiter(split_nodes_delimiter(split_nodes_delimiter([convert_node], "`", TextType.CODE), "_", TextType.ITALIC), "**", TextType.BOLD)))
    return node_list