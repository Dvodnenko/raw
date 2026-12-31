from datetime import timedelta


def format_duration(seconds: int | float | timedelta) -> str:
    if isinstance(seconds, timedelta):
        seconds = seconds.total_seconds()
    
    total_seconds = int(seconds)
    if total_seconds == 0:
        return "0s"

    hours, remainder = divmod(total_seconds, 3600)
    minutes, secs = divmod(remainder, 60)

    parts = []
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if secs:
        parts.append(f"{secs}s")

    return " ".join(parts)


def format_session(s: dict):
    start_time = s["start_time"].strftime("%a %b %d %H:%M")
    if s["end_time"]:
        end_time = s["end_time"].strftime("%H:%M")
    else:
        end_time = "\033[1;42m now \033[0m"

    duration = " " + format_duration(s["duration"])
    duration += " "*(12-len(duration))

    f = f"#{s["id"]} {start_time} - {end_time} {duration} [{",".join(s["tags"])}] {s["description"]}"
    if s.get("summary"):
        f += f"\n    {s["summary"]}"
    return f

def bold(text: str) -> str:
    return f"\033[1m{text}\033[0m"
