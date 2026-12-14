from .start import handle_start
from .stop import handle_stop
from .edit import handle_edit
from .find import handle_find
from .remove import handle_remove


HANDLERS = {
    "start": handle_start,
    "stop": handle_stop,
    "edit": handle_edit,
    "find": handle_find,
    "remove": handle_remove,
    "rm": handle_remove,    
}
