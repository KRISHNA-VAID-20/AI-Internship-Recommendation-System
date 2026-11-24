"""
Database module for SQLite storage.
Preserves existing student profiles and non-destructively adds tables for
learning roadmaps, milestones, and saved progress.
"""

import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB_FILE = ROOT / "backend" / "profiles.db"


def init_db():
    """
    Initializes database tables safely without modifying or dropping any existing data.
    """
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_FILE) as con:
        # Existing table preserved intact
        con.execute("""
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                profile_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        # New non-destructive table for generated learning roadmaps
        con.execute("""
            CREATE TABLE IF NOT EXISTS saved_roadmaps (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                target_role TEXT NOT NULL,
                roadmap_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        # New table for milestone check-off progress tracking
        con.execute("""
            CREATE TABLE IF NOT EXISTS roadmap_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roadmap_id INTEGER NOT NULL,
                week_number INTEGER NOT NULL,
                is_completed INTEGER DEFAULT 0,
                updated_at TEXT NOT NULL,
                UNIQUE(roadmap_id, week_number)
            )
        """)

        # New table for student application tracking
        con.execute("""
            CREATE TABLE IF NOT EXISTS applied_internships (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                internship_id INTEGER NOT NULL,
                applied_at TEXT NOT NULL,
                UNIQUE(student_name, internship_id)
            )
        """)

        con.commit()


def get_db_connection():
    return sqlite3.connect(DB_FILE)
