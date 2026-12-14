from argparse import Namespace

from duckdb import connect

from ..cmds import _Sentinel
from ...config import db_path


def handle_edit(args: Namespace):
    if args.tags is not _Sentinel:
        if "__TOTAL" in args.tags:
            print("forbidden tag: __TOTAL")
            exit(1)
    valid_fields = ("description", "tags", "start_time", "end_time")
    updates = {k: v for k, v in args.__dict__.items() 
               if k in valid_fields and v is not _Sentinel}

    set_clause = ", ".join(f"{col} = ${col}" for col in updates.keys())
    query = f"UPDATE sessions SET {set_clause} WHERE id = $id"
    with connect(db_path) as con:
        con.execute(query, {"id": args.id, **updates})
