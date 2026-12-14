from argparse import Namespace

from duckdb import connect

from ...config import db_path
from .formatting import format_session


def handle_find(args: Namespace):
    orderby = args.orderby or "id"

    query = "SELECT * FROM sessions"
    if args.filters:
        query += f" WHERE {args.filters}"
    query += f" order by {orderby}"
    if args.r:
        query += " desc"
    with connect(db_path) as con:
        cur = con.execute(query, None)
        cols = [d[0] for d in cur.description]
        dicts = [dict(zip(cols, row)) for row in cur.fetchall()]

    for s in dicts:
        print(format_session(s)) 
