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

def get_metrics(limit=100):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    cursor = conn.execute("""
        SELECT * FROM metrics
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    records = cursor.fetchall()
    conn.close()

    return [dict(row) for row in records]

def get_latest_metric():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory= sqlite3.Row

    cursor = conn.execute("""
        SELECT* FROM metrics
        ORDER BY id DESC
        LIMIT 1
    """)

    record = cursor.fetchone()
    conn.close()

    return dict(record) if record else None

def get_metrics_summary():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    cursor = conn.execute("""
       SELECT
       COUNT(*) AS total_checks,
       SUM(CASE WHEN status = 'UP' THEN 1 ELSE 0 END) AS healthy_checks,
       SUM(CASE WHEN status = 'DEGRADED' THEN 1 ELSE 0 END) AS degraded_checks,
       SUM(CASE WHEN status = 'DOWN' THEN 1 ELSE 0 END) AS down_checks,
       AVG(response_time) AS avg_response_time,
       AVG(cpu) AS avg_cpu,
       AVG(ram) AS avg_ram,
       AVG(disk) AS avg_disk
       FROM metrics;
    """)

    record=cursor.fetchone()
    conn.close()

    return dict(record)
