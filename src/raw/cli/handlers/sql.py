from argparse import Namespace

from duckdb import connect

from ...config import db_path


def handle_sql(args: Namespace):
    with connect(db_path) as con:
        con.execute(args.sql)
        if args.p:
            result = con.fetchall()
            for r in result:
                print(r)
