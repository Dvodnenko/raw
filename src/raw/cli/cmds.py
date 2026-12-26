from argparse import _SubParsersAction

from dateparser import parse


def list_parser(l: str) -> list[str]:
    return l.split(",")

def parse_filters(raw_filters: str):
    islist = True
    for symbol in raw_filters:
        if not (symbol.isdigit() or symbol == ","):
            islist = False

    return f"id IN ({raw_filters})" if islist else raw_filters


_Sentinel = object()

def register_commands(subs: _SubParsersAction):
    start = subs.add_parser("start")
    start.add_argument("description")
    start.add_argument("--tags", type=list_parser)
    start.add_argument("--start_time", type=parse)
    start.add_argument("--end_time", type=parse)

    stop = subs.add_parser("stop", prefix_chars="-+")
    stop.add_argument("filters", type=parse_filters)
    stop.add_argument("--description", default=_Sentinel)
    stop.add_argument("--tags", type=list_parser, default=None, dest="set_tags")
    stop.add_argument("+tags", type=list_parser, default=None, dest="add_tags")
    stop.add_argument("-tags", type=list_parser, default=None, dest="rm_tags")
    stop.add_argument("--start_time", type=parse, default=_Sentinel)
    stop.add_argument("--end_time", type=parse, default=_Sentinel)

    find = subs.add_parser("find")
    find.add_argument("filters", nargs="?", default="")
    find.add_argument("--vs", nargs="?", default="")
    find.add_argument("--cst", type=float, default=.7)
    find.add_argument("--orderby", default="id")
    find.add_argument("-r", action="store_true")

    stats = subs.add_parser("stats")
    stats.add_argument("filters", nargs="?", default="")
    stats.add_argument("--vs", nargs="?", default="")
    stats.add_argument("--cst", type=float, default=.7)
    stats.add_argument("--rankby", default="total_duration")

    edit = subs.add_parser("edit", prefix_chars="-+")
    edit.add_argument("filters", type=parse_filters)
    edit.add_argument("--description", default=_Sentinel)
    edit.add_argument("--tags", type=list_parser, default=None, dest="set_tags")
    edit.add_argument("+tags", type=list_parser, default=None, dest="add_tags")
    edit.add_argument("-tags", type=list_parser, default=None, dest="rm_tags")
    edit.add_argument("--start_time", type=parse, default=_Sentinel)
    edit.add_argument("--end_time", type=parse, default=_Sentinel)

    remove = subs.add_parser("remove", aliases=["rm"])
    remove.add_argument("filters", type=parse_filters)

    sql = subs.add_parser("sql")
    sql.add_argument("sql")
    sql.add_argument("-p", action="store_true")
