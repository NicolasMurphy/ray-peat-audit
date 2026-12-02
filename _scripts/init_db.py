from __future__ import annotations

import pathlib
import sqlite3

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "_data" / "audit.sqlite"
SCHEMA_PATH = ROOT / "_scripts" / "schema.sql"


def get_conn(db_path: pathlib.Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db(db_path: pathlib.Path = DB_PATH) -> None:
    for sub in ["_data/raw_html", "_data/clean_text", "_data/staging", "Claims", "Sources", "Articles", "Views"]:
        (ROOT / sub).mkdir(parents=True, exist_ok=True)
    conn = get_conn(db_path)
    try:
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.commit()
    finally:
        conn.close()
    print(f"Initialized database at {db_path}")


if __name__ == "__main__":
    init_db()
