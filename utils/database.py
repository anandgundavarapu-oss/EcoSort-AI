
import sqlite3
from pathlib import Path
from datetime import datetime

# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "ecosort.db"


def get_connection():
    """Create a connection to the SQLite database."""

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


def initialize_database():
    """Create the classification history table."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS classifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            confidence REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()


def save_classification(category, confidence):
    """Save a waste classification record."""

    connection = get_connection()

    cursor = connection.cursor()

    timestamp = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    cursor.execute("""
        INSERT INTO classifications (
            category,
            confidence,
            timestamp
        )
        VALUES (?, ?, ?)
    """, (
        category,
        confidence,
        timestamp
    ))

    connection.commit()

    connection.close()


def get_classification_history():
    """Retrieve all saved classification records."""

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, confidence, timestamp
        FROM classifications
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    history = []

    for record in records:

        history.append({
            "category": record[0],
            "confidence": record[1],
            "time": record[2]
        })

    return history
