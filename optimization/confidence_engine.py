import pandas as pd
import sqlite3

DB_FILE = "optimization/system_memory.db"

def memory_confidence(state_vector):

    try:
        with sqlite3.connect(DB_FILE) as conn:
            df = pd.read_sql_query("SELECT * FROM telemetry", conn)

        if len(df) < 30:
            return 0.0   

        similar = df[
            (df["event_rate"].sub(state_vector["event_rate"]).abs() < 25) &
            (df["queue_size"].sub(state_vector["queue_size"]).abs() < 25)
        ]

        confidence = len(similar) / len(df)

        return min(confidence, 1.0)

    except:
        return 0.0