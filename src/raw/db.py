import duckdb


def init(url: str):
    with duckdb.connect(url) as con:
        con.execute("CREATE SEQUENCE IF NOT EXISTS id_seq")
        con.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY DEFAULT nextval('id_seq'),
                description VARCHAR,
                tags VARCHAR[],
                started_at TIMESTAMP NOT NULL,
                ended_at TIMESTAMP
            )
        """)

def insert(url: str, session: dict):
    query = """
    INSERT INTO sessions (description, tags, started_at, ended_at) 
    VALUES ($description, $tags, $started_at, $ended_at)"""
    with duckdb.connect(url) as con:
        con.execute(query, session)

def find(url: str) -> list[dict]:
    with duckdb.connect(url) as con:
        cur = con.execute("SELECT * FROM sessions", None)
        cols = [d[0] for d in cur.description]
        dicts = [dict(zip(cols, row)) for row in cur.fetchall()]
    return dicts
