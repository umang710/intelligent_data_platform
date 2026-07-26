import sqlite3
import os
from datetime import datetime

DB_FILE = "optimization/system_memory.db"


def compute_efficiency(event_rate, throughput, latency, queue_size, risk_level):

    risk_map = {
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3
    }

    risk_score = risk_map.get(risk_level, 2)

    efficiency = (
        throughput * 0.4
        - latency * 0.3
        - queue_size * 0.2
        - risk_score * 10
    )

    return round(efficiency, 2)


def get_connection():
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    return sqlite3.connect(DB_FILE)


def initialize_memory():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS telemetry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            event_rate REAL,
            queue_size REAL,
            throughput REAL,
            latency REAL,
            risk_level TEXT,
            action TEXT,
            efficiency REAL
        )
    ''')
    conn.commit()
    conn.close()


def store_experience(state):
    efficiency = compute_efficiency(
        state["event_rate"],
        state["throughput"],
        state["latency"],
        state["queue_size"],
        state["risk_level"]
    )

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO telemetry (
                event_rate, queue_size, throughput, latency, risk_level, action, efficiency
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            state["event_rate"],
            state["queue_size"],
            state["throughput"],
            state["latency"],
            state["risk_level"],
            state["action"],
            efficiency
        ))
        conn.commit()
    except sqlite3.OperationalError:
        pass
    finally:
        conn.close()