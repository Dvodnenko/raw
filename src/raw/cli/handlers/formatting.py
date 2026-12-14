from datetime import timedelta


def format_timedelta(t: timedelta):
    s = str(t)
    return s[:s.rfind(":")]

def format_session(s: dict):
    start_time = s["start_time"].strftime("%a %b %d %H:%M")
    f = f"#{s["id"]} {start_time} - {s["end_time"].strftime("%H:%M") if s["end_time"] else "now"} {format_timedelta(s["duration"]) if s["duration"] else ''}  [{",".join(s["tags"])}] {s["description"]}"
    return f
