"""
Database layer — SQLite with tables for users, tenders, bids, and
verification results.
"""

import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "gem_platform.db",
)


def get_db():
    """Get a database connection with row factory."""

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db():
    """Create all tables if they don't exist."""

    conn = get_db()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('officer', 'bidder')),
            organization TEXT DEFAULT '',
            phone TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS tenders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tender_number TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT DEFAULT 'General',
            estimated_value REAL DEFAULT 0,
            emd_amount REAL DEFAULT 0,
            bid_opening_date TEXT NOT NULL,
            bid_closing_date TEXT NOT NULL,
            delivery_period TEXT DEFAULT '',
            status TEXT DEFAULT 'open' CHECK(status IN ('open', 'closed', 'awarded', 'cancelled')),
            created_by INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (created_by) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS tender_documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tender_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            file_content BLOB,
            extracted_text TEXT,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (tender_id) REFERENCES tenders(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS bids (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tender_id INTEGER NOT NULL,
            bidder_id INTEGER NOT NULL,
            status TEXT DEFAULT 'submitted' CHECK(status IN ('submitted', 'under_review', 'qualified', 'disqualified', 'withdrawn')),
            qualification_status TEXT DEFAULT 'PENDING',
            compliant_count INTEGER DEFAULT 0,
            non_compliant_count INTEGER DEFAULT 0,
            review_count INTEGER DEFAULT 0,
            pending_count INTEGER DEFAULT 0,
            total_requirements INTEGER DEFAULT 0,
            notes TEXT DEFAULT '',
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (tender_id) REFERENCES tenders(id) ON DELETE CASCADE,
            FOREIGN KEY (bidder_id) REFERENCES users(id),
            UNIQUE(tender_id, bidder_id)
        );

        CREATE TABLE IF NOT EXISTS bid_documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bid_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            file_content BLOB,
            extracted_text TEXT,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (bid_id) REFERENCES bids(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS requirements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tender_id INTEGER NOT NULL,
            req_id TEXT NOT NULL,
            category TEXT DEFAULT 'Other',
            requirement_text TEXT NOT NULL,
            mandatory INTEGER DEFAULT 1,
            conditions TEXT DEFAULT '[]',
            required_document TEXT,
            source_page INTEGER,
            evidence TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (tender_id) REFERENCES tenders(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS verification_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bid_id INTEGER NOT NULL,
            requirement_db_id INTEGER NOT NULL,
            req_id TEXT NOT NULL,
            status TEXT DEFAULT 'PENDING',
            matched_document TEXT,
            evidence_found TEXT,
            confidence REAL DEFAULT 0.0,
            remarks TEXT DEFAULT '',
            verified_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (bid_id) REFERENCES bids(id) ON DELETE CASCADE,
            FOREIGN KEY (requirement_db_id) REFERENCES requirements(id) ON DELETE CASCADE
        );
    """)

    conn.commit()
    conn.close()


def seed_demo_data():
    """Create demo users if none exist."""

    conn = get_db()
    cursor = conn.cursor()

    # Check if users exist
    count = cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    if count == 0:
        from passlib.context import CryptContext
        _pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

        # Demo Officer
        cursor.execute("""
            INSERT INTO users (username, email, password_hash, full_name, role, organization, phone)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "officer1",
            "officer@oilindia.com",
            _pwd.hash("officer123"),
            "Rajesh Kumar",
            "officer",
            "Oil India Limited",
            "+91-9876543210",
        ))

        # Demo Bidder
        cursor.execute("""
            INSERT INTO users (username, email, password_hash, full_name, role, organization, phone)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "bidder1",
            "contact@sunrisepaper.com",
            _pwd.hash("bidder123"),
            "Amit Sharma",
            "bidder",
            "Sunrise Paper Mart Pvt. Ltd.",
            "+91-9876543211",
        ))

        # Another Bidder
        cursor.execute("""
            INSERT INTO users (username, email, password_hash, full_name, role, organization, phone)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "bidder2",
            "info@qualitypapers.com",
            _pwd.hash("bidder123"),
            "Priya Mehta",
            "bidder",
            "Quality Papers Ltd.",
            "+91-9876543212",
        ))

    conn.commit()
    conn.close()
