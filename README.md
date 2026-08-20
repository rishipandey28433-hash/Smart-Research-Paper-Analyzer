# Research Paper Analyzer 📄🔬

An intelligent, SaaS-grade academic document intelligence platform designed to parse, evaluate, and provide deep insights on research papers.

## 🚀 Key Features

- **PDF Parsing & Extraction**: Fast text extraction via PyMuPDF (\itz\).
- **Reference-Based Similarity Check**: Document-level TF-IDF cosine similarity comparison against reference papers corpus with calibrated heuristic fallback.
- **Academic Writing & Grammar Intelligence**: Identifies complex/overlong sentences, academic phrasing redundancies, and subject-verb agreement issues with sentence previews.
- **Linguistic & Structural Metrics**: Instant statistics on word count, sentence count, paragraph count, character density, average sentence length, and Flesch readability scores.
- **Keyword Intelligence**: Automated domain keyword frequency and distribution extraction.
- **Modern SaaS Dashboard UI**: Sleek, responsive interface with drag-and-drop uploader, animated metrics, print-ready reports, and analysis history.
- **Automated Database Migrations**: Self-healing SQLite schema management.

## 📦 Requirements

- Python 3.10+
- Flask
- PyMuPDF
- scikit-learn
- numpy
- pandas
- nltk

## 🛠️ Quick Start Guide

1. **Activate Virtual Environment:**
   `powershell
   .\.venv\Scripts\Activate.ps1
   `

2. **Install Dependencies (if not already installed):**
   `ash
   pip install -r requirements.txt
   `

3. **Run the Application:**
   `ash
   python app.py
   `

4. **Open in Browser:**
   Navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📁 Project Structure

`
Research-Paper-Analyzer/
├── app.py                 # Flask server, route controller & DB migrations
├── analyzer.py            # Academic text parser, NLP metrics & similarity engine
├── analysis_history.db    # SQLite persistent history store
├── requirements.txt       # Project dependencies
├── static/
│   └── style.css          # Modern SaaS CSS design system
├── templates/
│   ├── index.html         # Landing & Drag-and-Drop upload dashboard
│   ├── result.html        # Comprehensive analysis report dashboard
│   └── history.html       # Historical analysis records table
├── uploads/               # Uploaded PDF cache
└── reference_docs/        # Reference PDFs corpus for similarity comparison
`
