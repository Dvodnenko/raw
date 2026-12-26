from argparse import Namespace

from duckdb import connect

from ..cmds import _Sentinel
from ...config import db_path


def handle_edit(args: Namespace):
    if args.set_tags and (args.add_tags or args.rm_tags):
        print("cannot pass both --tags and +tags/-tags")
        exit(1)

    valid_fields = ("start_time", "end_time")
    updates = {k: v for k, v in args.__dict__.items() 
               if k in valid_fields and v is not _Sentinel}
    

    set_clause = ", ".join(f"{col} = ${col}" for col in updates.keys()).strip()
    query = f"""
    UPDATE sessions
    SET
        {set_clause+"," if set_clause else ""}
        description = computed.new_description,
        tags = computed.new_tags,
        embedding = embed_session(computed.new_tags, computed.new_description)
    FROM (
        SELECT 
            id,
            COALESCE($description, description) AS new_description,
            list_distinct(
                list_filter(
                    CASE 
                        WHEN $set_tags IS NOT NULL THEN $set_tags
                        ELSE list_concat(coalesce(tags, []), coalesce($add_tags, []))
                    END,
                    lambda x: NOT list_contains(coalesce($rm_tags, []), x)
                )
            ) AS new_tags
        FROM sessions
        WHERE {args.filters}
    ) AS computed
    WHERE sessions.id = computed.id;
    """

    updates["set_tags"] = args.set_tags
    updates["add_tags"] = args.add_tags
    updates["rm_tags"] = args.rm_tags
    updates["description"] = args.description if args.description is not _Sentinel else None

    from ...embed import register_embed_function
    with connect(db_path) as con:
        register_embed_function(con)
        con.execute(query, updates)
