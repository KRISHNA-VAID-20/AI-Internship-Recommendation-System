"""
Database module for SQLite storage.
Preserves existing student profiles and non-destructively adds tables for
learning roadmaps, milestones, saved progress, and live synced internship feeds.
"""

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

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

        # Real-time live internships table
        con.execute("""
            CREATE TABLE IF NOT EXISTS live_internships (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                company TEXT NOT NULL,
                sector TEXT NOT NULL,
                location TEXT NOT NULL,
                stipend INTEGER NOT NULL,
                duration TEXT NOT NULL,
                description TEXT NOT NULL,
                skills_json TEXT NOT NULL,
                degrees_json TEXT NOT NULL,
                branches_json TEXT NOT NULL,
                apply_url TEXT NOT NULL,
                portal_name TEXT NOT NULL,
                is_pm_scheme INTEGER DEFAULT 0,
                is_live INTEGER DEFAULT 1,
                source_feed TEXT NOT NULL,
                posted_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)

        # Live sync metadata
        con.execute("""
            CREATE TABLE IF NOT EXISTS live_sync_meta (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                last_synced_at TEXT NOT NULL,
                total_synced INTEGER NOT NULL,
                sources_json TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)

        con.commit()


def get_db_connection():
    return sqlite3.connect(DB_FILE)


def save_live_internships(items: List[Dict[str, Any]]) -> int:
    """
    Upserts a batch of live internship postings into the live_internships table.
    """
    now_iso = datetime.now(timezone.utc).isoformat()
    inserted_count = 0
    with sqlite3.connect(DB_FILE) as con:
        for item in items:
            con.execute("""
                INSERT INTO live_internships (
                    id, title, company, sector, location, stipend, duration,
                    description, skills_json, degrees_json, branches_json,
                    apply_url, portal_name, is_pm_scheme, is_live, source_feed,
                    posted_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    title=excluded.title,
                    company=excluded.company,
                    sector=excluded.sector,
                    location=excluded.location,
                    stipend=excluded.stipend,
                    duration=excluded.duration,
                    description=excluded.description,
                    skills_json=excluded.skills_json,
                    degrees_json=excluded.degrees_json,
                    branches_json=excluded.branches_json,
                    apply_url=excluded.apply_url,
                    portal_name=excluded.portal_name,
                    is_pm_scheme=excluded.is_pm_scheme,
                    is_live=1,
                    source_feed=excluded.source_feed,
                    posted_at=excluded.posted_at,
                    updated_at=excluded.updated_at
            """, (
                int(item["id"]),
                str(item.get("title", "")),
                str(item.get("company", "")),
                str(item.get("sector", "general")).lower(),
                str(item.get("location", "Remote")),
                int(item.get("stipend", 0)),
                str(item.get("duration", "3 months")),
                str(item.get("description", "")),
                json.dumps(item.get("skills", [])),
                json.dumps(item.get("eligible_degrees", ["Any"])),
                json.dumps(item.get("eligible_branches", ["Any"])),
                str(item.get("apply_url", "https://pminternship.mca.gov.in/app/login")),
                str(item.get("portal_name", "Official Portal")),
                1 if item.get("is_pm_scheme") else 0,
                1,
                str(item.get("source_feed", "live_feed")),
                str(item.get("posted_at", now_iso)),
                now_iso
            ))
            inserted_count += 1
        con.commit()
    return inserted_count


def get_all_live_internships() -> List[Dict[str, Any]]:
    """
    Fetches all currently cached live internships from SQLite.
    """
    try:
        with sqlite3.connect(DB_FILE) as con:
            con.row_factory = sqlite3.Row
            rows = con.execute("""
                SELECT * FROM live_internships ORDER BY id ASC
            """).fetchall()

            results = []
            for r in rows:
                results.append({
                    "id": r["id"],
                    "title": r["title"],
                    "company": r["company"],
                    "sector": r["sector"],
                    "location": r["location"],
                    "stipend": r["stipend"],
                    "duration": r["duration"],
                    "description": r["description"],
                    "skills": json.loads(r["skills_json"]),
                    "eligible_degrees": json.loads(r["degrees_json"]),
                    "eligible_branches": json.loads(r["branches_json"]),
                    "apply_url": r["apply_url"],
                    "portal_name": r["portal_name"],
                    "is_pm_scheme": bool(r["is_pm_scheme"]),
                    "is_live": bool(r["is_live"]),
                    "source_feed": r["source_feed"],
                    "posted_at": r["posted_at"]
                })
            return results
    except Exception:
        return []


def record_sync_status(total_synced: int, sources: List[str], status: str = "success") -> None:
    now_iso = datetime.now(timezone.utc).isoformat()
    with sqlite3.connect(DB_FILE) as con:
        con.execute("""
            INSERT INTO live_sync_meta (id, last_synced_at, total_synced, sources_json, status)
            VALUES (1, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                last_synced_at=excluded.last_synced_at,
                total_synced=excluded.total_synced,
                sources_json=excluded.sources_json,
                status=excluded.status
        """, (now_iso, total_synced, json.dumps(sources), status))
        con.commit()


def get_sync_status() -> Dict[str, Any]:
    try:
        with sqlite3.connect(DB_FILE) as con:
            con.row_factory = sqlite3.Row
            row = con.execute("SELECT * FROM live_sync_meta WHERE id = 1").fetchone()
            if row:
                return {
                    "last_synced_at": row["last_synced_at"],
                    "total_synced": row["total_synced"],
                    "sources": json.loads(row["sources_json"]),
                    "status": row["status"]
                }
    except Exception:
        pass
    return {
        "last_synced_at": None,
        "total_synced": 0,
        "sources": [],
        "status": "not_initialized"
    }
