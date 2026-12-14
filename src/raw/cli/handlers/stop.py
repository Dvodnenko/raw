from argparse import Namespace

from .edit import handle_edit


def handle_stop(args: Namespace):
    handle_edit(args)
