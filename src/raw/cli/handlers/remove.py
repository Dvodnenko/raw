from argparse import Namespace

from duckdb import connect

from ...config import db_path


def handle_remove(args: Namespace):
    with connect(db_path) as con:
        con.execute(f"DELETE FROM sessions WHERE {args.filters}")
