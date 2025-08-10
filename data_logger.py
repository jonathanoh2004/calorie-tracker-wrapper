import json
from datetime import datetime
import os

LOG_FILE = "food_log.json"

def log_meal(meal_description, calories, portion=None):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "meal": meal_description,
        "portion": portion,
        "estimated_calories": calories
    }

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            json.dump([entry], f, indent=4)
    else:
        with open(LOG_FILE, "r+") as f:
            data = json.load(f)
            data.append(entry)
            f.seek(0)
            json.dump(data, f, indent=4)

    print("Meal logged!\n")


def get_today_total():
    if not os.path.exists(LOG_FILE):
        return 0

    today = datetime.now().date()
    total = 0

    with open(LOG_FILE, "r") as f:
        data = json.load(f)
        for entry in data:
            entry_date = datetime.fromisoformat(entry["timestamp"]).date()
            if entry_date == today:
                total += entry.get("estimated_calories", 0)

    return total
