import sqlite3
import json
from datetime import datetime, timedelta


# adapters & converters
sqlite3.register_adapter(datetime, lambda dt: int(dt.timestamp()))
sqlite3.register_adapter(list, json.dumps)

sqlite3.register_converter("TIMESTAMP_INT", lambda b: datetime.fromtimestamp(int(b)))
sqlite3.register_converter("JSON_LIST", lambda b: json.loads(b.decode("utf-8")))
sqlite3.register_converter("DURATION", lambda b: timedelta(seconds=int(b)))

# cruds

def init(url: str):
    with sqlite3.connect(
        url, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES,
    ) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT,
                tags JSON_LIST,
                start_time TIMESTAMP_INT NOT NULL,
                end_time TIMESTAMP_INT,
                duration DURATION GENERATED ALWAYS AS (end_time - start_time) VIRTUAL
            )
        """)

def add(url: str, session: dict):
    query = """
    INSERT INTO sessions (description, tags, start_time, end_time) 
    VALUES ($description, $tags, $start_time, $end_time)"""
    with sqlite3.connect(
        url, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES,
    ) as con:
        con.execute(query, session)

def find(url: str, filters: str, params: dict) -> list[dict]:
    query = "SELECT * FROM sessions"
    if filters:
        query += f" WHERE {filters}"
    query += f" order by {params["orderby"]}"
    if params.get("r"):
        query += " desc"
    with sqlite3.connect(
        url, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES,
    ) as con:
        cur = con.execute(query)
        cols = [d[0] for d in cur.description]
        dicts = [dict(zip(cols, row)) for row in cur.fetchall()]
    return dicts

def edit(url: str, id: int, updates: dict):
    set_clause = ", ".join(f"{col} = ${col}" for col in updates.keys())
    query = f"UPDATE sessions SET {set_clause} WHERE id = $id"
    with sqlite3.connect(
        url, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES,
    ) as con:
        con.execute(query, {"id": id, **updates})

def remove(url: str, filters: str):
    with sqlite3.connect(
        url, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES,
    )as con:
        con.execute(f"DELETE FROM sessions WHERE {filters}")


init("db.sqlite3")
