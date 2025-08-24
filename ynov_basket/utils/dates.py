from datetime import datetime

def fmt_date(date_str: str) -> str:
    if not date_str:
        return ""
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S%z", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(date_str, fmt).strftime("%d/%m/%Y")
        except ValueError:
            continue
    try:
        if len(date_str) >= 10:
            return f"{date_str[8:10]}/{date_str[5:7]}/{date_str[0:4]}"
    except Exception:
        pass
    return date_str
