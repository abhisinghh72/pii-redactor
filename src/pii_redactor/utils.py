from docx import Document


def read_docx(path: str) -> str:
    """
    Read all text from a DOCX document,
    including paragraphs and tables.
    """

    document = Document(path)

    blocks = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            blocks.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    if paragraph.text.strip():
                        blocks.append(paragraph.text)

    return "\n".join(blocks)


def get_context(text, start, end, window=60):

    left = max(0, start-window)
    right = min(len(text), end+window)

    return text[left:right].replace("\n", " ")