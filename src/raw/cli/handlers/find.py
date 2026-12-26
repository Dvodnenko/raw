from argparse import Namespace
from datetime import timedelta

from duckdb import connect

from ...config import db_path
from .formatting import format_session, format_duration


def handle_find(args: Namespace):
    orderby = args.orderby or "start_time"

    query = f"""
        SELECT 
            id,
            description,
            tags,
            start_time,
            end_time,
            {"array_cosine_similarity(embedding, ?::FLOAT[384]) AS score," if args.vs else ""}
            CASE
                WHEN duration IS NULL THEN (now() - start_time)
                ELSE duration
            END AS duration
            FROM sessions
            WHERE 
                ({args.filters or 'TRUE'})
                {f"AND score >= {args.cst}" if args.vs else ""}
        """
    query += f" ORDER BY {orderby}"
    if args.r:
        query += " DESC"
    with connect(db_path) as con:
        params = []
        if args.vs:
            from ...embed import model
            params.append(list(model.embed(args.vs))[0])
        cur = con.execute(query, params)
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
