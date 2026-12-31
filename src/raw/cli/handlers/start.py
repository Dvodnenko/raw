from argparse import Namespace
from datetime import datetime

from duckdb import connect

from ...config import db_path


def handle_start(args: Namespace):
    if args.tags:
        if "__TOTAL" in args.tags:
            print("forbidden tag: __TOTAL")
            exit(1)

    session = {
        "description": args.description,
        "summary": args.summary,
        "tags": args.tags,
        "start_time": args.start_time,
        "end_time": args.end_time,
    }

    query = """
    INSERT INTO sessions (description, summary, tags, start_time, end_time) 
    VALUES ($description, $summary, $tags, $start_time, $end_time)"""
    with connect(db_path) as con:
        cur = con.execute("SELECT id, description FROM sessions WHERE end_time IS NULL")
        active = cur.fetchone()
        if active:
            print("active session already exists: #{}: {}".format(*active))
        if not active:
            con.execute(query, session)
    if active:
        exit(1)
