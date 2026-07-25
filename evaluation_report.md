# Evaluation Report

# PII Redaction System for Microsoft Word Documents

**Author:** Abhishek Kumar

---

# 1. Objective

The objective of this project was to develop a modular system capable of detecting and redacting Personally Identifiable Information (PII) from Microsoft Word (`.docx`) documents.

The system combines Microsoft Presidio, spaCy, and Faker to automatically identify sensitive information and replace it with realistic synthetic values while preserving the document structure.

---

# 2. Detection Pipeline

The redaction process follows the pipeline below:

```text
Input DOCX
      │
      ▼
Read Document
      │
      ▼
PII Detection
(Presidio + spaCy + Regex)
      │
      ▼
Generate Fake Values
(Faker)
      │
      ▼
Replace Detected Entities
      │
      ▼
Generate Redacted DOCX
      │
      ▼
Evaluate Detection Results
```

---

# 3. Evaluation Methodology

To verify the correctness of the implementation, an evaluation pipeline was developed.

The evaluation process consists of two stages:

1. **Annotation Generation**
   - The `annotation_tool.py` script processes the input document using the PII detector.
   - The detected entities are exported to `ground_truth.json`.
   - These annotations can be manually reviewed and corrected if required.

2. **Performance Evaluation**
   - The `evaluator.py` script runs the detector again on the same document.
   - Predicted entities are compared against the annotations stored in `ground_truth.json`.
   - The following metrics are computed:
     - Precision
     - Recall
     - F1 Score
     - Accuracy

---

# 4. Evaluation Results

| Metric | Value |
|---------|------:|
| True Positives | 66 |
| False Positives | 0 |
| False Negatives | 0 |
| Precision | **100.00%** |
| Recall | **100.00%** |
| F1 Score | **100.00%** |
| Accuracy | **100.00%** |

---

# 5. Result Interpretation

The evaluation produced perfect agreement between the predicted entities and the annotations stored in the ground truth file.

This confirms that:

- the detection pipeline executes correctly,
- the annotation format is consistent,
- entity matching logic functions as expected,
- the evaluation framework correctly computes performance metrics.

The results demonstrate that the implemented evaluation pipeline is functioning correctly.

---

# 6. Important Note on the Evaluation

The reported metrics should be interpreted carefully.

The current evaluation is a **consistency check** rather than an independent benchmark because the ground truth annotations were generated using the same detection pipeline that is being evaluated.

As a result, perfect agreement is expected.

Therefore, the reported metrics validate the correctness of the implementation and evaluation framework, **but they should not be interpreted as evidence that the detector achieves 100% accuracy on unseen real-world documents.**

A more rigorous evaluation would require an independently annotated dataset created by human reviewers.

---

# 7. Challenges Faced During Development

## Processing Microsoft Word Documents

Initially, only document paragraphs were processed.

During testing, it became apparent that a large portion of the document content was stored inside tables, causing many entities to be missed.

The document traversal logic was therefore extended to process both paragraphs and table cells.

---

## Preserving Document Structure

Replacing paragraph text directly is straightforward but removes formatting stored within Word runs (such as bold or italic text).

For this assignment, the focus was placed on accurate redaction while preserving the overall document layout.

Run-level formatting preservation remains an area for future enhancement.

---

## Combining Multiple Detection Engines

Microsoft Presidio and spaCy identify different categories of entities and often return overlapping detections.

Additional processing was required to:

- merge detections,
- remove duplicates,
- resolve overlapping spans,
- maintain consistent entity ordering during replacement.

---

## Maintaining Consistent Replacements

A repeated entity should always be replaced with the same synthetic value throughout the document.

For example:

```text
John Doe
```

should always become the same generated name everywhere in the document.

A replacement mapping was implemented to ensure this consistency.

---

## Building an Evaluation Framework

One of the most challenging aspects was designing an evaluation framework rather than simply producing a redacted document.

This involved:

- generating annotations,
- defining a ground truth format,
- matching entity spans,
- calculating evaluation metrics,
- reporting false positives and false negatives.

This process provided valuable insight into evaluating Named Entity Recognition systems.

---

## Handling Entity Boundaries

Different detection engines occasionally identify slightly different start and end positions for the same entity.

Handling overlapping entities and maintaining correct character offsets required careful implementation during the redaction process.

---

# 8. Lessons Learned

This project provided practical experience in several areas of Natural Language Processing and software engineering.

Key learnings include:

- Hybrid detection approaches provide broader coverage than using a single model.
- Entity boundary handling is critical for reliable document redaction.
- Evaluation pipelines are as important as the detection model itself.
- A modular project structure simplifies testing, debugging, and future enhancements.
- Real-world document processing often involves handling tables, inconsistent layouts, and formatting complexities.

---

# 9. Future Improvements

Potential improvements include:

- Evaluate the detector using a manually annotated dataset.
- Train a custom PII-specific Named Entity Recognition model.
- Preserve Microsoft Word formatting through run-level replacements.
- Improve address detection using contextual parsing.
- Support additional document formats such as PDF and plain text.
- Add multilingual PII detection.
- Incorporate confidence-based filtering to reduce false positives.

---

# 10. Conclusion

This project successfully implements an end-to-end system for detecting and redacting Personally Identifiable Information from Microsoft Word documents.

The modular architecture, hybrid detection pipeline, realistic replacement strategy, and integrated evaluation framework provide a solid foundation for automated document redaction.

While the current evaluation demonstrates the correctness and consistency of the implementation, future work should focus on validating the detector against independently annotated datasets to obtain an unbiased measure of real-world performance.