from argparse import Namespace
from datetime import datetime

from duckdb import connect

from ...config import db_path


def handle_start(args: Namespace):
    session = {
        "description": args.description,
        "tags": args.tags or [],
        "start_time": args.start_time or datetime.now(),
        "end_time": args.end_time,
    }

    query = """
    INSERT INTO sessions (description, tags, start_time, end_time) 
    VALUES ($description, $tags, $start_time, $end_time)"""
    with connect(db_path) as con:
        con.execute(query, session)
