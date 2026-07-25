from docx import Document


def load_document(file_path: str) -> Document:
    """
    Load a DOCX document.
    """
    return Document(file_path)


def get_text_blocks(document: Document):
    """
    Return every paragraph in the document,
    including paragraphs inside tables.
    """

    paragraphs = []

    # Normal paragraphs
    paragraphs.extend(document.paragraphs)

    # Paragraphs inside tables
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                paragraphs.extend(cell.paragraphs)

    return paragraphs


def save_document(document: Document, output_path: str):
    """
    Save the modified document.
    """
    document.save(output_path)