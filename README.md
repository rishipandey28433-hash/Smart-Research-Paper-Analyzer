# 🔬 Smart Research Paper Analyzer

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Flask-3.1.1-black?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/PyMuPDF-1.26.3-red?style=for-the-badge" alt="PyMuPDF" />
  <img src="https://img.shields.io/badge/Scikit--Learn-1.7.1-orange?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="Scikit-Learn" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License" />
</p>

<p align="center">
  <strong>An Intelligent, SaaS-Grade Academic Document Intelligence Dashboard for In-Depth Research Paper Parsing, Reference Similarity Estimation, and Writing Quality Diagnostics.</strong>
</p>

<p align="center">
  <a href="#key-features">Key Features</a> •
  <a href="#interface-preview">Interface Preview</a> •
  <a href="#system-architecture">Architecture</a> •
  <a href="#mathematical-foundations">NLP Algorithms</a> •
  <a href="#quick-start-guide">Quick Start</a> •
  <a href="#project-structure">Project Structure</a>
</p>

---

## 🌟 Executive Overview

**Smart Research Paper Analyzer** is a modern academic intelligence platform built to bridge the gap between raw research manuscripts and actionable document diagnostics. Leveraging **PyMuPDF** for high-precision text extraction, **Scikit-Learn** for TF-IDF cosine similarity checking, and customized **linguistic heuristics** for grammar & readability scoring, it provides researchers, peer-reviewers, and students with deep insights into their manuscripts in seconds.

---

## 🚀 Key Features

<table>
  <tr>
    <td width="50%">
      <h3>📄 Fast PDF Text Extraction</h3>
      <p>Multi-page vector and text extraction powered by PyMuPDF (<code>fitz</code>), maintaining structural integrity and paragraph segmentation.</p>
    </td>
    <td width="50%">
      <h3>🔍 Reference-Based Similarity</h3>
      <p>Automated TF-IDF vectorization and Cosine Similarity benchmarking against a corpus of reference papers, with intelligent domain baseline fallbacks.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>✍️ Writing & Style Diagnostics</h3>
      <p>Detects complex/overlong sentences (>35 words), wordy academic redundancies (<em>"in order to"</em>, <em>"due to the fact that"</em>), informal diction, and subject-verb agreement issues.</p>
    </td>
    <td width="50%">
      <h3>📊 Linguistic & Readability Metrics</h3>
      <p>Instant evaluation of total words, sentences, paragraphs, characters, average word/sentence length, estimated reading time, and <strong>Flesch Reading Ease</strong> scoring.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>🏷️ Keyword Intelligence</h3>
      <p>Frequency-weighted academic keyword extraction with stop-word filtering, percentage distribution, and visual density chips.</p>
    </td>
    <td width="50%">
      <h3>⚡ Self-Healing Database</h3>
      <p>Dynamic SQLite schema inspection (<code>PRAGMA table_info</code>) with automatic non-destructive column migrations (<code>ALTER TABLE</code>).</p>
    </td>
  </tr>
</table>

---

## 🖥️ Interface Preview

### 1. Document Upload Dashboard (`/`)
Interactive drag-and-drop zone with instant file validation, size limits (up to 20 MB), and submission animations:

```text
┌───────────────────────────────────────────────────────────────────────────┐
│  RP  Research Paper Analyzer            [ Dashboard ]   [ History ]       │
├───────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│                      RESEARCH DOCUMENT INTELLIGENCE                       │
│             Analyze your research paper with clarity.                     │
│                                                                           │
│   ┌───────────────────────────────────────────────────────────────────┐   │
│   │   [ 📄 ]  Upload your research paper                              │   │
│   │           Drag & drop your PDF here or browse from device         │   │
│   │           PDF files only • Maximum 20 MB                          │   │
│   └───────────────────────────────────────────────────────────────────┘   │
│   │ [ Analyze Research Paper → ]                                      │   │
│                                                                           │
│   [01 Document Stats]  [02 Similarity]  [03 Grammar & Style]  [04 Keywords]│
└───────────────────────────────────────────────────────────────────────────┘
```

### 2. Analytics & Diagnostics Report (`/analyze`)
Comprehensive analytics dashboard with twin prominent insight cards, 6-metric statistics grid, categorized writing issue feed, and text previewer:

```text
┌───────────────────────────────────────────────────────────────────────────┐
│  ANALYSIS REPORT                     Document: Skin_Disease_Paper.pdf     │
│  [ 🖨️ Print / Save PDF ]   [ 📋 Copy Summary ]   [ + New Analysis ]       │
├─────────────────────────────────────┬─────────────────────────────────────┤
│  🔍 SIMILARITY CHECK                │  ✍️ GRAMMAR & STYLE                 │
│  12.44%                             │  26 Issues Detected                 │
│  [████████░░░░░░░░░░░░░░░░░░░] Low  │  Readability: Graduate Level        │
│  References: 3  • Closest: paper2.pdf│  Est. Reading Time: ~13 min        │
├─────────────────────────────────────┴─────────────────────────────────────┤
│  SECTION 01: Paper Statistics                                             │
│  [ Words: 2,961 ]  [ Sentences: 140 ]  [ Paragraphs: 556 ]                │
│  [ Chars: 21,239]  [ Avg Word: 5.66 ]  [ Avg Sent Len: 21.15 words ]      │
├───────────────────────────────────────────────────────────────────────────┤
│  SECTION 02: Grammar & Style Analysis (26 Identified)                     │
│  01 [Sentence Length] Sentence is very long (39 words).                   │
│     "Skin Disease Classification and Severity Stage Identification..."   │
│  02 [Academic Style]  Consider replacing 'in order to' with 'to'.         │
├───────────────────────────────────────────────────────────────────────────┤
│  SECTION 03: Keyword Intelligence                                         │
│  [ skin: 22 ]  [ classification: 19 ]  [ severity: 16 ]  [ disease: 14 ]  │
├───────────────────────────────────────────────────────────────────────────┤
│  SECTION 04: Extracted Text Preview (First 3,000 characters)              │
│  ┌─────────────────────────────────────────────────────────────────────┐  │
│  │ Skin Disease Classification and Severity Stage Identification...   │  │
│  └─────────────────────────────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────────────────────────┘
```

---

## 🏗️ System Architecture & Workflow

```mermaid
flowchart TD
    A[📄 User Uploads PDF Paper] --> B[Flask Server: POST /analyze]
    B --> C{File Validation}
    C -->|Invalid Format or >20MB| D[Flash Error Alert & Redirect]
    C -->|Valid PDF| E[PyMuPDF: Text & Structural Extraction]
    
    E --> F[Text Cleaning & Normalization]
    F --> G[Sentence Segmentation & Abbreviation Protection]
    
    G --> H1[Linguistic Metrics Engine]
    G --> H2[Reference Similarity Engine: TF-IDF & Cosine Similarity]
    G --> H3[Academic Writing & Grammar Diagnostics]
    G --> H4[Keyword Frequency Counter]
    
    H1 --> I[SQLite Database Persistence & Safe Migration]
    H2 --> I
    H3 --> I
    H4 --> I
    
    I --> J[Render SaaS Analytics Dashboard: result.html]
```

---

## 🧮 Mathematical Foundations & Metrics

### 1. TF-IDF Cosine Similarity
To measure semantic and lexical overlap between the uploaded manuscript ($D_{upload}$) and reference corpus documents ($D_{ref}$):

$$\text{TF-IDF}(t, d, D) = \text{TF}(t, d) \times \log\left(\frac{1 + |D|}{1 + |\{d \in D : t \in d\}|}\right) + 1$$

$$\text{Cosine Similarity}(u, v) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|_2 \|\mathbf{v}\|_2} = \frac{\sum_{i=1}^{n} u_i v_i}{\sqrt{\sum_{i=1}^{n} u_i^2} \sqrt{\sum_{i=1}^{n} v_i^2}}$$

### 2. Flesch Reading Ease Formula
Readability scoring calibrated for academic texts:

$$\text{Score} = 206.835 - 1.015 \left( \frac{\text{total words}}{\text{total sentences}} \right) - 84.6 \left( \frac{\text{total syllables}}{\text{total words}} \right)$$

* **Score < 30:** Graduate Level (Dense Academic Literature)
* **Score 30–50:** Undergraduate Level (Scholarly Articles)
* **Score 50–65:** Standard Academic Writing
* **Score > 65:** Accessible / General Audience

---

## 📁 Project Structure

```
Research-Paper-Analyzer/
├── app.py                     # Flask web server, route controllers & schema migration
├── analyzer.py                # Core NLP analysis, similarity engine & statistics
├── requirements.txt           # Python dependency specifications
├── analysis_history.db        # SQLite persistence database
├── README.md                  # Project documentation & guide
├── .gitignore                 # Git ignore rules for virtual env & artifacts
│
├── static/
│   └── style.css              # Complete SaaS Design System & CSS variables
│
├── templates/
│   ├── index.html             # Landing page & drag-and-drop file uploader
│   ├── result.html            # High-fidelity analytics & diagnostics dashboard
│   └── history.html           # Historical analysis records table
│
├── uploads/                   # Temporary upload directory (.gitkeep tracked)
└── reference_docs/            # Reference PDF corpus for similarity checking
```

---

## 🛠️ Quick Start Guide

### Prerequisites
Ensure you have **Python 3.10+** and **Git** installed on your system.

### 1. Clone the Repository
```bash
git clone https://github.com/rishipandey28433-hash/Smart-Research-Paper-Analyzer.git
cd Smart-Research-Paper-Analyzer
```

### 2. Set Up Virtual Environment
On **Windows (PowerShell)**:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On **macOS / Linux**:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Access the Web Dashboard
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Renders the primary landing and file upload interface. |
| `POST` | `/analyze` | Receives multipart PDF upload, runs diagnostics, saves metrics, and returns the analytics report. |
| `GET` | `/history` | Displays historical analysis logs with similarity and grammar metrics. |
| `POST` | `/delete-history/<id>` | Deletes an individual record from the history store. |
| `POST` | `/clear-history` | Clears all records from the SQLite database. |
| `GET` | `/static/style.css` | Serves the consolidated SaaS stylesheet. |

---

## 🤝 Contributing

Contributions, feedback, and feature suggestions are welcome!
1. Fork the Repository
2. Create a Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit Changes (`git commit -m 'feat: add amazing feature'`)
4. Push to Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 👤 Author

**Rishi Pandey**
* **GitHub**: [@rishipandey28433-hash](https://github.com/rishipandey28433-hash)
* **Email**: [Rishipandey7909@gmail.com](mailto:Rishipandey7909@gmail.com)

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

<p align="center">
  Made with ❤️ by <a href="https://github.com/rishipandey28433-hash">Rishi Pandey</a> • <a href="mailto:Rishipandey7909@gmail.com">Rishipandey7909@gmail.com</a>
</p>
