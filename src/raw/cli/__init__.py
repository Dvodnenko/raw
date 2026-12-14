import argparse

from .cmds import register_commands
from .handlers import HANDLERS


parser = argparse.ArgumentParser(prog="raw")
subs = parser.add_subparsers(dest="command", required=True)
register_commands(subs)


def main():
    args = parser.parse_args()
    handler = HANDLERS[args.command]
    handler(args)
