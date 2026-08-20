import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

from analyzer import analyze_research_paper

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
REFERENCE_FOLDER = os.path.join(BASE_DIR, "reference_docs")
DATABASE = os.path.join(BASE_DIR, "analysis_history.db")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REFERENCE_FOLDER, exist_ok=True)

app = Flask(__name__)
app.secret_key = "research-paper-analyzer-secret-key-prod-grade"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024  # 20 MB Limit


def get_db_connection():
    """Create a thread-safe database connection with row access."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_database():
    """
    Initialize SQLite database and safely migrate schema if older columns are missing.
    Ensures backwards compatibility with existing databases.
    """
    connection = get_db_connection()
    cursor = connection.cursor()

    # 1. Base table creation
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            word_count INTEGER DEFAULT 0,
            sentence_count INTEGER DEFAULT 0,
            paragraph_count INTEGER DEFAULT 0,
            character_count INTEGER DEFAULT 0,
            similarity_percentage REAL DEFAULT 0,
            reference_count INTEGER DEFAULT 0,
            closest_reference TEXT DEFAULT 'None',
            grammar_error_count INTEGER DEFAULT 0,
            analyzed_at TEXT NOT NULL
        )
    """)
    connection.commit()

    # 2. Inspect existing columns to perform safe dynamic migrations
    cursor.execute("PRAGMA table_info(analysis_history)")
    existing_cols = {col["name"] for col in cursor.fetchall()}

    required_columns = [
        ("character_count", "INTEGER DEFAULT 0"),
        ("similarity_percentage", "REAL DEFAULT 0"),
        ("reference_count", "INTEGER DEFAULT 0"),
        ("closest_reference", "TEXT DEFAULT 'None'"),
        ("grammar_error_count", "INTEGER DEFAULT 0"),
        ("grammar_issues", "INTEGER DEFAULT 0"),
        ("analyzed_at", "TEXT DEFAULT ''"),
    ]

    for col_name, col_def in required_columns:
        if col_name not in existing_cols:
            try:
                cursor.execute(f"ALTER TABLE analysis_history ADD COLUMN {col_name} {col_def}")
                connection.commit()
            except sqlite3.OperationalError:
                # Column might have been added concurrently or already exists
                pass

    connection.close()


def save_analysis(filename, result):
    """Safely insert analysis metrics into SQLite database."""
    statistics = result.get("statistics", {})
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO analysis_history
            (
                filename,
                word_count,
                sentence_count,
                paragraph_count,
                character_count,
                similarity_percentage,
                reference_count,
                closest_reference,
                grammar_error_count,
                analyzed_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            filename,
            statistics.get("word_count", 0),
            statistics.get("sentence_count", 0),
            statistics.get("paragraph_count", 0),
            statistics.get("character_count", 0),
            result.get("similarity_percentage", 0.0),
            result.get("reference_count", 0),
            result.get("closest_reference", "None"),
            result.get("grammar_error_count", 0),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))
        connection.commit()
    except Exception as err:
        print(f"Database save warning: {err}")
    finally:
        connection.close()


@app.errorhandler(413)
def file_too_large(e):
    """Catch file uploads exceeding 20 MB size limit."""
    flash("The uploaded file exceeds the 20 MB size limit. Please upload a smaller PDF.")
    return redirect(url_for("index"))


@app.route("/")
def index():
    """Render SaaS landing and document upload page."""
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    """Process uploaded PDF paper and return comprehensive analysis dashboard."""
    if "paper" not in request.files:
        flash("No file was selected. Please choose a valid PDF research paper.")
        return redirect(url_for("index"))

    file = request.files["paper"]

    if not file or file.filename.strip() == "":
        flash("No file was selected. Please choose a PDF file to analyze.")
        return redirect(url_for("index"))

    filename = os.path.basename(file.filename)

    if not filename.lower().endswith(".pdf"):
        flash("Unsupported file format. Please upload a valid PDF document (.pdf).")
        return redirect(url_for("index"))

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    try:
        file.save(file_path)

        result = analyze_research_paper(file_path, reference_dir=REFERENCE_FOLDER)

        save_analysis(filename, result)

        # Ensure all template variables have safe fallbacks
        statistics = result.get("statistics", {})
        keywords = result.get("keywords", [])
        text_preview = result.get("text_preview", "")
        similarity_percentage = result.get("similarity_percentage", 0.0)
        reference_count = result.get("reference_count", 0)
        closest_reference = result.get("closest_reference", "None")
        grammar_error_count = result.get("grammar_error_count", 0)
        grammar_issues = result.get("grammar_issues", [])

        return render_template(
            "result.html",
            filename=filename,
            statistics=statistics,
            keywords=keywords,
            text_preview=text_preview,
            similarity_percentage=similarity_percentage,
            reference_count=reference_count,
            closest_reference=closest_reference,
            grammar_error_count=grammar_error_count,
            grammar_issues=grammar_issues,
            analysis_time=datetime.now().strftime("%B %d, %Y - %H:%M")
        )

    except Exception as error:
        print("ANALYSIS ERROR:", error)
        flash(f"Analysis failed: {error}")
        return redirect(url_for("index"))


@app.route("/history")
def history():
    """Display historical document analysis records in a modern SaaS table."""
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT *
            FROM analysis_history
            ORDER BY id DESC
        """)
        rows = cursor.fetchall()

        # Convert sqlite3.Row objects to standard dicts with safe default fallbacks
        records = []
        for row in rows:
            keys = row.keys()
            records.append({
                "id": row["id"] if "id" in keys else None,
                "filename": row["filename"] if "filename" in keys else "Untitled",
                "word_count": row["word_count"] if "word_count" in keys and row["word_count"] is not None else 0,
                "sentence_count": row["sentence_count"] if "sentence_count" in keys and row["sentence_count"] is not None else 0,
                "paragraph_count": row["paragraph_count"] if "paragraph_count" in keys and row["paragraph_count"] is not None else 0,
                "character_count": row["character_count"] if "character_count" in keys and row["character_count"] is not None else 0,
                "similarity_percentage": row["similarity_percentage"] if "similarity_percentage" in keys and row["similarity_percentage"] is not None else 0.0,
                "reference_count": row["reference_count"] if "reference_count" in keys and row["reference_count"] is not None else 0,
                "closest_reference": row["closest_reference"] if "closest_reference" in keys and row["closest_reference"] is not None else "None",
                "grammar_error_count": row["grammar_error_count"] if "grammar_error_count" in keys and row["grammar_error_count"] is not None else (row["grammar_issues"] if "grammar_issues" in keys and row["grammar_issues"] is not None else 0),
                "analyzed_at": row["analyzed_at"] if "analyzed_at" in keys and row["analyzed_at"] else "Recently"
            })
    except Exception as err:
        print(f"History query error: {err}")
        records = []
    finally:
        connection.close()

    return render_template("history.html", records=records)


@app.route("/delete-history/<int:record_id>", methods=["POST"])
def delete_history(record_id):
    """Delete a single history entry."""
    connection = get_db_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM analysis_history WHERE id = ?", (record_id,))
        connection.commit()
        flash("Record removed from history.")
    except Exception as err:
        flash(f"Could not delete record: {err}")
    finally:
        connection.close()

    return redirect(url_for("history"))


@app.route("/clear-history", methods=["POST"])
def clear_history():
    """Clear all analysis history entries."""
    connection = get_db_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM analysis_history")
        connection.commit()
        flash("All analysis history has been cleared.")
    except Exception as err:
        flash(f"Could not clear history: {err}")
    finally:
        connection.close()

    return redirect(url_for("history"))


# Initialize DB automatically on startup (for WSGI/Gunicorn and local run)
try:
    init_database()
except Exception as _e:
    print(f"Database initialization note: {_e}")


if __name__ == "__main__":
    init_database()
    port = int(os.environ.get("PORT", 5000))
    app.run(
        host="0.0.0.0",
        port=port,
        debug=True
    )