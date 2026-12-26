from argparse import Namespace

from duckdb import connect

from ...config import db_path


def handle_sql(args: Namespace):
    from ...embed import register_embed_function
    with connect(db_path) as con:
        register_embed_function(con)
        con.execute(args.sql)
        if args.p:
            result = con.fetchall()
            for r in result:
                print(r)
