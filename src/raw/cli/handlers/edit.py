from argparse import Namespace

from duckdb import connect

from ..cmds import _Sentinel
from ...config import db_path


def handle_edit(args: Namespace):
    if args.set_tags and (args.add_tags or args.rm_tags):
        print("cannot pass both --tags and +tags/-tags")
        exit(1)

    valid_fields = ("description", "start_time", "end_time")
    updates = {k: v for k, v in args.__dict__.items() 
               if k in valid_fields and v is not _Sentinel}
    if args.set_tags:
        updates["tags"] = args.set_tags

    set_clause = ", ".join(f"{col} = ${col}" for col in updates.keys())
    query = f"""
    UPDATE sessions
    SET {set_clause}
    FROM (
        SELECT 
            id,
            list_distinct(
                list_filter(
                    CASE 
                        WHEN $set_tags IS NOT NULL THEN $set_tags
                        ELSE list_concat(coalesce(tags, []), coalesce($add_tags, []))
                    END,
                    x -> NOT list_contains(coalesce($rm_tags, []), x)
                )
            ) AS new_tags
        FROM sessions
        WHERE {args.filters}
    ) AS computed
    WHERE sessions.id = computed.id;
    """

    with connect(db_path) as con:
        con.execute(query, updates)
