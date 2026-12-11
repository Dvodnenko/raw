import argparse
from datetime import datetime, timedelta

from ..db import add, find, edit, remove
from ..config import db_path
from .cmds import _Sentinel


def format_timedelta(t: timedelta):
    s = str(t)
    return s[:s.rfind(":")]

def format_session(s: dict):
    start_time = s["start_time"].strftime("%a %b %d %H:%M")
    f = f"#{s["id"]} {start_time} - {s["end_time"].strftime("%H:%M") if s["end_time"] else "now"} {format_timedelta(s["duration"]) if s["duration"] else ''}  [{",".join(s["tags"])}] {s["description"]}"
    return f


def handle_start(args: argparse.Namespace):
    session = {
        "description": args.description,
        "tags": args.tags or [],
        "start_time": args.start_time or datetime.now(),
        "end_time": args.end_time,
    }
    add(db_path, session)

def handle_stop(args: argparse.Namespace):
    handle_edit(args)

def handle_find(args: argparse.Namespace):
    sessions = find(
        db_path,
        args.filters,
        {
            "orderby": args.orderby,
            "r": args.r,
        }
    )
    for s in sessions:
        print(format_session(s)) 

def handle_edit(args: argparse.Namespace):
    valid_fields = ("description", "tags", "start_time", "end_time")
    updates = {k: v for k, v in args.__dict__.items() 
               if k in valid_fields and v is not _Sentinel}
    edit(db_path, args.id, updates)

def handle_remove(args: argparse.Namespace):
    remove(db_path, args.filters)
