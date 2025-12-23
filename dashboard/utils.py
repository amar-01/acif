import json
import os
import pandas as pd

# 🔥 Absolute project root
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE_PATH = os.path.join(PROJECT_ROOT, "server", "storage")

def load_json(filename):
    path = os.path.join(BASE_PATH, filename)

    if not os.path.exists(path):
        return pd.DataFrame()

    try:
        with open(path, "r") as f:
            data = json.load(f)
        return pd.DataFrame(data)
    except json.JSONDecodeError:
        return pd.DataFrame()
