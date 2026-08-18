import sqlite3
from datetime import datetime

DB_NAME = "/app/data/monitor.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            status TEXT NOT NULL,
            response_time REAL,
            uptime REAL,
            cpu REAL,
            ram REAL,
            disk REAL
        )
    """)

    conn.commit()
    conn.close()


def save_metric(status, response_time, uptime, cpu, ram, disk):
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        INSERT INTO metrics
        (timestamp, status, response_time, uptime, cpu, ram, disk)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().isoformat(),
        status,
        response_time,
        uptime,
        cpu,
        ram,
        disk
    ))

    conn.commit()
    conn.close()
