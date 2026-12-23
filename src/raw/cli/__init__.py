import argparse

from ..config import db_path
from ..db import init
from .cmds import register_commands
from .handlers import HANDLERS


parser = argparse.ArgumentParser(prog="raw")
subs = parser.add_subparsers(dest="command", required=True)
register_commands(subs)


def main():
    init(db_path, True)
    args = parser.parse_args()
    handler = HANDLERS[args.command]
    handler(args)
