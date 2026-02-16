import json
import os

STATUS_FILE = "ooo_status.json"

def is_out_of_office():
    """Checks if the user is out of office."""
    if not os.path.exists(STATUS_FILE):
        return False
    
    try:
        with open(STATUS_FILE, "r") as f:
            data = json.load(f)
            return data.get("is_ooo", False)
    except Exception as e:
        print(f"Error reading status: {e}")
        return False

def set_status(is_ooo):
    """Sets the OOO status."""
    with open(STATUS_FILE, "w") as f:
        json.dump({"is_ooo": is_ooo}, f)
