import os
import tempfile
import time

import streamlit as st

from src.pii_redactor.detector import PiiDetector
from src.pii_redactor.document_utils import (
    get_text_blocks,
    load_document,
    save_document,
)
from src.pii_redactor.redactor import PiiRedactor


st.set_page_config(
    page_title="PII Redaction System",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ PII Redaction System")
st.markdown(
    """
Automatically detect and redact Personally Identifiable Information (PII)
from Microsoft Word documents using **Microsoft Presidio**, **spaCy** and **Faker**.
"""
)

st.divider()

uploaded_file = st.file_uploader(
    "Upload a Microsoft Word (.docx) file",
    type=["docx"],
)

if uploaded_file is not None:

    st.success(f"Uploaded: **{uploaded_file.name}**")

    if st.button("🚀 Redact Document", use_container_width=True):

        detector = PiiDetector()
        redactor = PiiRedactor()

        start_time = time.time()

        with st.spinner("Redacting document..."):

            with tempfile.TemporaryDirectory() as temp_dir:

                input_path = os.path.join(temp_dir, uploaded_file.name)

                with open(input_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                output_path = os.path.join(
                    temp_dir,
                    f"redacted_{uploaded_file.name}",
                )

                document = load_document(input_path)

                paragraphs = get_text_blocks(document)

                total_entities = 0

                entity_counts = {}

                for paragraph in paragraphs:

                    if not paragraph.text.strip():
                        continue

                    entities = detector.detect(paragraph.text)

                    total_entities += len(entities)

                    for entity in entities:
                        entity_counts[entity.entity_type] = (
                            entity_counts.get(entity.entity_type, 0) + 1
                        )

                    paragraph.text = redactor.redact(
                        paragraph.text,
                        entities,
                    )

                save_document(
                    document,
                    output_path,
                )

                processing_time = time.time() - start_time

                st.success("✅ Document redacted successfully!")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Entities Detected",
                    total_entities,
                )

                col2.metric(
                    "Entity Types",
                    len(entity_counts),
                )

                col3.metric(
                    "Processing Time",
                    f"{processing_time:.2f} sec",
                )

                st.divider()

                st.subheader("Detected Entity Distribution")

                if entity_counts:

                    st.table(
                        {
                            "Entity Type": entity_counts.keys(),
                            "Count": entity_counts.values(),
                        }
                    )

                st.divider()

                with open(output_path, "rb") as file:

                    st.download_button(
                        label="⬇️ Download Redacted Document",
                        data=file,
                        file_name=f"redacted_{uploaded_file.name}",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True,
                    )