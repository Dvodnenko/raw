from pathlib import Path

from duckdb import connect


def init(url: str, verbose: bool = False):
    if verbose and not Path(url).exists():
        print(f"warning: database at {url} not found. creating")

    with connect(url) as con:
        con.execute("CREATE SEQUENCE IF NOT EXISTS id_seq")
        con.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY DEFAULT nextval('id_seq'),
                description VARCHAR,
                tags VARCHAR[],
                start_time TIMESTAMP NOT NULL,
                end_time TIMESTAMP,
                embedding FLOAT[384],
                duration INTERVAL GENERATED ALWAYS AS (end_time - start_time) VIRTUAL
            )
        """)
