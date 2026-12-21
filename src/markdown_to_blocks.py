def markdown_to_blocks(markdown):
    block_strings = []
    cleaned_strings = []
    block_strings = markdown.split("\n\n")
    for block in block_strings:
        cleaned_block = block.strip()
        if cleaned_block != "":
            cleaned_strings.append(cleaned_block)
    return cleaned_strings
