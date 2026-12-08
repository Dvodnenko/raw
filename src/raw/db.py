import duckdb


def init(url: str):
    with duckdb.connect(url) as con:
        con.execute("CREATE SEQUENCE IF NOT EXISTS id_seq")
        con.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY DEFAULT nextval('id_seq'),
                description VARCHAR,
                tags VARCHAR[],
                start_time TIMESTAMP NOT NULL,
                end_time TIMESTAMP,
                duration INTERVAL GENERATED ALWAYS AS (end_time - start_time) VIRTUAL
            )
        """)

def add(url: str, session: dict):
    query = """
    INSERT INTO sessions (description, tags, start_time, end_time) 
    VALUES ($description, $tags, $start_time, $end_time)"""
    with duckdb.connect(url) as con:
        con.execute(query, session)

def find(url: str, filters: str, params: dict) -> list[dict]:
    query = "SELECT * FROM sessions"
    if filters:
        query += f" WHERE {filters}"
    query += f" order by {params["orderby"]}"
    if params.get("r"):
        query += " desc"
    with duckdb.connect(url) as con:
        cur = con.execute(query, None)
        cols = [d[0] for d in cur.description]
        dicts = [dict(zip(cols, row)) for row in cur.fetchall()]
    return dicts

def edit(url: str, id: int, updates: dict):
    set_clause = ", ".join(f"{col} = ${col}" for col in updates.keys())
    query = f"UPDATE sessions SET {set_clause} WHERE id = $id"
    with duckdb.connect(url) as con:
        con.execute(query, {"id": id, **updates})

def remove(url: str, id: int):
    with duckdb.connect(url) as con:
        con.execute("DELETE FROM sessions WHERE id = $id", {"id": id})
