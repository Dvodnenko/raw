from .start import handle_start
from .stop import handle_stop
from .edit import handle_edit
from .find import handle_find
from .stats import handle_stats
from .remove import handle_remove
from .sql import handle_sql


HANDLERS = {
    "start": handle_start,
    "stop": handle_stop,
    "edit": handle_edit,
    "find": handle_find,
    "stats": handle_stats,
    "remove": handle_remove,
    "rm": handle_remove,
    "sql": handle_sql,
}
