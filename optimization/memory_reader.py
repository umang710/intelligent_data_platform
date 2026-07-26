import pandas as pd
import sqlite3

DB_FILE = "optimization/system_memory.db"

def get_similar_experience(state):

    try:
        with sqlite3.connect(DB_FILE) as conn:
            df = pd.read_sql_query("SELECT * FROM telemetry", conn)
    except Exception:
        return None

    if len(df) < 50:
        return None

    # relaxed similarity band
    similar = df[
        (abs(df["event_rate"] - state["event_rate"]) < 25) &
        (abs(df["queue_size"] - state["queue_size"]) < 40)
    ]

    if len(similar) < 5:
        return None

    # pick best past action
    best = similar.sort_values("efficiency", ascending=False).iloc[0]

    return best["action"]