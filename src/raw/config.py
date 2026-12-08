from pathlib import Path

from .db import init


config_path = Path.home() / ".config" / "raw.txt"
if not config_path.exists():
    config_path.touch()
    print("config file created")

    with open(config_path, "w+") as config_file:
        print("select the (absolute) path to your database:")
        db_path = Path(input())
        init(db_path)
        config_file.write(str(db_path))
        print("database initialized")

with open(config_path, "r") as config_file:
    db_path = config_file.read()
