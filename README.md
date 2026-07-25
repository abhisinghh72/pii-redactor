# 🛡️ PII Redaction System

A modular Python application that detects and redacts Personally Identifiable Information (PII) from Microsoft Word (`.docx`) documents using **Microsoft Presidio**, **spaCy**, and **Faker**.

The system automatically identifies sensitive information and replaces it with realistic fake values while preserving the original document structure.

---

## 🌐 Live Demo

**Try the application here:**

🔗 **https://pii-redactor-e7r6kyjavcggn3zjjgaxe9.streamlit.app/**

---

## ✨ Features

- Detects multiple types of Personally Identifiable Information (PII)
- Replaces detected PII with realistic synthetic values
- Preserves the original DOCX document structure
- Hybrid detection using Microsoft Presidio and spaCy
- Consistent replacement of repeated entities
- Interactive Streamlit web application
- Modular and extensible project structure
- Evaluation pipeline for measuring detection performance

---

## 📌 Supported PII Types

| Entity Type | Detection Method |
|-------------|------------------|
| Person Name | spaCy |
| Organization | spaCy |
| Location | spaCy |
| Email Address | Presidio |
| Phone Number | Presidio |
| Credit Card Number | Presidio |
| Social Security Number (SSN) | Presidio |
| IP Address | Presidio |
| Date/Time | Presidio |
| Postal Address | Regular Expression |

---

## 🛠️ Technologies Used

- Python 3.11+
- Microsoft Presidio
- spaCy
- Faker
- python-docx
- Streamlit
- Regular Expressions

---

## 📂 Project Structure

```text
pii-redactor/
│
├── input/
├── output/
├── evaluation/
│   ├── annotation_tool.py
│   ├── evaluator.py
│   ├── ground_truth.json
│   └── results.json
│
├── src/
│   └── pii_redactor/
│       ├── detector.py
│       ├── replacer.py
│       ├── redactor.py
│       ├── document_utils.py
│       ├── entities.py
│       └── metrics.py
│
├── streamlit_app.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/abhisinghh72/pii-redactor.git
cd pii-redactor
```

Create a virtual environment (recommended):

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Streamlit App

Start the web application:

```bash
streamlit run streamlit_app.py
```

The application will be available at:

```
http://localhost:8501
```

---

## 💻 Running from the Command Line

```bash
python main.py
```

Input documents should be placed inside the `input/` directory.

The redacted document will be saved to the `output/` directory.

---

## 🔄 Workflow

```
Input DOCX
      │
      ▼
Read Document
      │
      ▼
Detect PII
(Presidio + spaCy + Regex)
      │
      ▼
Generate Fake Replacements
      │
      ▼
Redact Document
      │
      ▼
Save Redacted DOCX
      │
      ▼
Evaluation
```

---

## 📊 Evaluation

The project includes an evaluation framework for measuring detection performance.

Metrics include:

- Precision
- Recall
- F1 Score
- Accuracy

The evaluation utilities are located inside the `evaluation/` directory.

---

## 📷 Streamlit Application

The web interface allows users to:

- Upload a DOCX document
- Automatically detect sensitive information
- Redact the document
- Download the redacted version
- View the number of detected entities
- View processing statistics

---

## ⚠️ Limitations

- Supports only Microsoft Word (`.docx`) files.
- Address detection is based on regular expressions and may not capture every address format.
- Detection accuracy depends on the capabilities of Microsoft Presidio and spaCy.
- Complex document formatting inside individual text runs may not always be perfectly preserved.

---

## 🔮 Future Improvements

- PDF support
- OCR for scanned documents
- Custom-trained NER model
- Multilingual PII detection
- Improved address detection
- Batch document processing
- User authentication and cloud storage integration

---

## 👨‍💻 Author

**Abhishek Kumar**

B.Tech, Computational Mathematics 
National Institute of Technology Agartala

---

## 📄 License

This project was developed as part of the Scaler AI Labs Assignment and is intended for educational purposes.