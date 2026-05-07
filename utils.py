from datetime import datetime, timedelta

def calculate_days_left(start_date, duration, total_pause_days, is_paused, pause_start):
    start_date = datetime.strptime(start_date, "%Y-%m-%d")

    if is_paused and pause_start:
        today = datetime.strptime(pause_start, "%Y-%m-%d")
    else:
        today = datetime.now()

    end_date = start_date + timedelta(days=duration + total_pause_days)
    return (end_date - today).days