"""Split a markdown document into prose and fenced code blocks."""

FENCE = "```"


def split_blocks(text):
    """Return a list of (kind, body) pairs for the given document.

    kind is "code" for fenced blocks and "prose" for everything else.
    Fence lines are kept inside the code block so the body can be written
    back byte for byte.
    """
    lines = text.splitlines(keepends=True)
    blocks = []
    buffer = []
    in_code = False

    for line in lines:
        if line.strip().startswith(FENCE):
            if in_code:
                buffer.append(line)
                blocks.append(("code", "".join(buffer)))
                buffer = []
                in_code = False
            else:
                if buffer:
                    blocks.append(("prose", "".join(buffer)))
                buffer = [line]
                in_code = True
            continue
        buffer.append(line)

    if buffer:
        kind = "code" if in_code else "prose"
        blocks.append((kind, "".join(buffer)))

    return blocks
