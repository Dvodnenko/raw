from argparse import Namespace
from datetime import timedelta

from duckdb import connect

from ...config import db_path
from .formatting import bold, format_duration


def handle_stats(args: Namespace):
    rankby = args.rankby or "total_duration"

    filters = f"WHERE {args.filters}" if args.filters else ""

    query = f"""
        WITH filtered AS (
            SELECT 
                duration,
                CASE 
                    WHEN tags IS NULL OR len(tags) = 0 THEN ['untagged']
                    ELSE tags
                END AS tags
            FROM sessions
            {filters}
        )
        SELECT 
            UNNEST(tags) AS tag,
            COUNT(*) AS session_count,
            SUM(epoch(duration)) AS total_duration
        FROM filtered
        GROUP BY tag

        UNION ALL

        SELECT 
            '__TOTAL' AS tag,
            COUNT(*) AS session_count,
            SUM(epoch(duration)) AS total_duration
        FROM filtered

        ORDER BY 
            CASE tag 
                WHEN '__TOTAL' THEN 2 
                WHEN 'untagged' THEN 1 
                ELSE 0 
            END ASC,
            {rankby} DESC;
    """

    with connect(db_path) as con:
        con.execute(query)
        result = con.fetchall()

    if len(result)-1 == 0:
        return

    total_duration = timedelta()
    count = 0

    longest_tag = max([len(r[0]) for r in result if r[0] != "__TOTAL"])

    for i, r in enumerate(result):
        if r[0] == "__TOTAL":
            total_duration = r[2]
            count = r[1]
            continue
        tl = len(r[0])
        print(f"#{i+1} {bold(r[0])}{" "*(longest_tag-tl+1)}{format_duration(r[2])}, {r[1]} session{'s' if str(r[1])[-1] != '1' else ''}")

    print()
    print(f"total duration – {format_duration(total_duration)}, in {count} session{'s' if str(r[1])[-1] != '1' else ''}")
