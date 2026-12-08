import argparse
from datetime import datetime

from ..db import add, find, edit, remove
from ..config import db_path
from .cmds import _Sentinel


def format_session(s: dict):
    start_time = s["started_at"].strftime("%a %b %d %H:%M")
    f = f"#{s["id"]} {start_time} - {s["ended_at"].strftime("%H:%M") if s["ended_at"] else "now"}   {s["description"]}"
    return f


def handle_start(args: argparse.Namespace):
    session = {
        "description": args.description,
        "tags": args.tags or [],
        "started_at": args.started_at or datetime.now(),
        "ended_at": args.ended_at,
    }
    add(db_path, session)

def handle_find(args: argparse.Namespace):
    sessions = find(db_path, args.filters)
    for s in sessions:
        print(format_session(s)) 

def handle_edit(args: argparse.Namespace):
    valid_fields = ("description", "tags", "started_at", "ended_at")
    updates = {k: v for k, v in args.__dict__.items() 
               if k in valid_fields and v is not _Sentinel}
    edit(db_path, args.id, updates)

def handle_remove(args: argparse.Namespace):
    remove(db_path, args.id)
