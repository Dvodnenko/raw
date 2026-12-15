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
    main_query = f"UPDATE sessions SET {set_clause} WHERE id = $id;" if updates else None
    tags_query = """
        UPDATE sessions
        SET tags = list_filter(
            list_distinct(list_concat(coalesce(tags, []), $add_tags)),
            lambda x: NOT list_contains($rm_tags, x)
        )
        WHERE id = $id
    """ if args.add_tags or args.rm_tags else None

    with connect(db_path) as con:
        if main_query: 
            con.execute(main_query, {
                "id": args.id,
                **updates
            })
        if tags_query:
            con.execute(tags_query, {
                "id": args.id,
                "add_tags": args.add_tags,
                "rm_tags": args.rm_tags,
            })
