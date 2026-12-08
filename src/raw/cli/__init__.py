import argparse

from .cmds import register_commands
from .handlers import handle_start, handle_stop, handle_find, handle_edit, handle_remove


parser = argparse.ArgumentParser(prog="raw")
subs = parser.add_subparsers(dest="command", required=True)
register_commands(subs)

handlers_ = {
    "start": handle_start,
    "stop": handle_stop,
    "find": handle_find,
    "edit": handle_edit,
    "remove": handle_remove,
    "rm": handle_remove,
}

def main():
    args = parser.parse_args()
    handler = handlers_[args.command]
    handler(args)
