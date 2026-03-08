from datetime import datetime

def calculate_hours_spent(start_time: datetime, end_time: datetime) -> float:
    if start_time and end_time:
        delta = end_time - start_time
        return round(delta.total_seconds() / 3600, 2)
    return 0