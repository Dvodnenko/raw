from argparse import Namespace
from datetime import timedelta

from duckdb import connect

from ...config import db_path
from .formatting import format_session, format_duration


def handle_find(args: Namespace):
    orderby = args.orderby or "start_time"

    query = """
        SELECT 
            id,
            description,
            summary,
            tags,
            start_time,
            end_time,
            CASE
                WHEN duration IS NULL THEN (now() - start_time)
                ELSE duration
            END AS duration
        FROM sessions"""
    if args.filters:
        query += f" WHERE {args.filters}"
    query += f" ORDER BY {orderby}"
    if args.r:
        query += " DESC"
    with connect(db_path) as con:
        cur = con.execute(query, None)
        cols = [d[0] for d in cur.description]
        dicts = [dict(zip(cols, row)) for row in cur.fetchall()]

    total_duration = timedelta()
    count = 0
    for s in dicts:
        total_duration += s["duration"]
        count += 1
        print(format_session(s)) 

    if count != 0: print()
    print(f"total duration – {format_duration(total_duration)}, in {count} session{'s' if str(count)[-1] != '1' else ''}")
