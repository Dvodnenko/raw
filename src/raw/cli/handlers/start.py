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
        "tags": args.tags or [],
        "start_time": args.start_time or datetime.now(),
        "end_time": args.end_time,
    }

    query = """
    INSERT INTO sessions (description, tags, start_time, end_time, embedding) 
    VALUES ($description, $tags, $start_time, $end_time, embed_session($tags, $description))"""

    from ...embed import register_embed_function
    with connect(db_path) as con:
        register_embed_function(con)
        con.execute(query, session)
