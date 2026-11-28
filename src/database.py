
import sqlite3
from pathlib import Path

# Project database location
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_FILE = PROJECT_ROOT / "data" / "growth_center.db"


def get_connection():
    """Connect to the Growth Center database."""
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_FILE)


def initialize_database():
    """Create the campaign table if it does not exist."""

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS campaigns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campaign_name TEXT NOT NULL,
            channel TEXT NOT NULL,
            budget REAL NOT NULL,
            target_attendees INTEGER NOT NULL,
            start_date TEXT,
            end_date TEXT,
            status TEXT NOT NULL DEFAULT 'Planned',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add performance columns to existing databases
    existing_columns = [
        row[1]
        for row in connection.execute(
            "PRAGMA table_info(campaigns)"
        ).fetchall()
    ]

    if "registrations" not in existing_columns:
        connection.execute("""
            ALTER TABLE campaigns
            ADD COLUMN registrations INTEGER NOT NULL DEFAULT 0
        """)

    if "verified_attendees" not in existing_columns:
        connection.execute("""
            ALTER TABLE campaigns
            ADD COLUMN verified_attendees INTEGER NOT NULL DEFAULT 0
        """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            description TEXT,
            assigned_to TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'Medium',
            status TEXT NOT NULL DEFAULT 'Not Started',
            due_date TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    connection.close()


def save_chat_message(role, content):
    """Save a chat message to the database."""

    connection = get_connection()

    connection.execute("""
        INSERT INTO chat_history (role, content)
        VALUES (?, ?)
    """, (role, content))

    connection.commit()
    connection.close()


def get_chat_history():
    """Retrieve previous chat messages."""

    connection = get_connection()

    rows = connection.execute("""
        SELECT role, content
        FROM chat_history
        ORDER BY id ASC
    """).fetchall()

    connection.close()

    return rows

def get_campaigns():
    """Retrieve all saved campaigns."""

    connection = get_connection()

    rows = connection.execute("""
        SELECT *
        FROM campaigns
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return rows


def create_campaign(
    campaign_name,
    channel,
    budget,
    target_attendees,
    start_date,
    end_date,
    status,
    notes
):
    """Save a new campaign."""

    connection = get_connection()

    connection.execute("""
        INSERT INTO campaigns (
            campaign_name,
            channel,
            budget,
            target_attendees,
            start_date,
            end_date,
            status,
            notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        campaign_name,
        channel,
        budget,
        target_attendees,
        start_date,
        end_date,
        status,
        notes
    ))

    connection.commit()
    connection.close()

def update_campaign(
    campaign_id,
    budget,
    target_attendees,
    status,
    notes
):
    """Update an existing campaign."""

    connection = get_connection()

    connection.execute("""
        UPDATE campaigns
        SET budget = ?,
            target_attendees = ?,
            status = ?,
            notes = ?
        WHERE id = ?
    """, (
        budget,
        target_attendees,
        status,
        notes,
        campaign_id
    ))

    connection.commit()
    connection.close()

def update_campaign_performance(
    campaign_id,
    registrations,
    verified_attendees
):
    """Update actual campaign performance."""

    connection = get_connection()

    connection.execute("""
        UPDATE campaigns
        SET registrations = ?,
            verified_attendees = ?
        WHERE id = ?
    """, (
        registrations,
        verified_attendees,
        campaign_id
    ))

    connection.commit()
    connection.close()

def delete_campaign(campaign_id):
    """Delete a campaign using its ID."""

    connection = get_connection()

    connection.execute("""
        DELETE FROM campaigns
        WHERE id = ?
    """, (campaign_id,))

    connection.commit()
    connection.close()



def create_task(
    task_name,
    description,
    assigned_to,
    priority,
    status,
    due_date
):
    """Create a task only if an identical task name does not exist."""

    connection = get_connection()

    existing_task = connection.execute("""
        SELECT id
        FROM tasks
        WHERE LOWER(TRIM(task_name)) = LOWER(TRIM(?))
        LIMIT 1
    """, (task_name,)).fetchone()

    if existing_task:
        connection.close()
        return False

    connection.execute("""
        INSERT INTO tasks (
            task_name,
            description,
            assigned_to,
            priority,
            status,
            due_date
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        task_name,
        description,
        assigned_to,
        priority,
        status,
        due_date
    ))

    connection.commit()
    connection.close()

    return True


def get_tasks():
    """Retrieve all execution tasks."""

    connection = get_connection()

    rows = connection.execute("""
        SELECT *
        FROM tasks
        ORDER BY due_date ASC
    """).fetchall()

    connection.close()

    return rows


def update_task(
    task_id,
    assigned_to,
    priority,
    status,
    due_date
):
    """Update an existing execution task."""

    connection = get_connection()

    connection.execute("""
        UPDATE tasks
        SET assigned_to = ?,
            priority = ?,
            status = ?,
            due_date = ?
        WHERE id = ?
    """, (
        assigned_to,
        priority,
        status,
        due_date,
        task_id
    ))

    connection.commit()
    connection.close()
