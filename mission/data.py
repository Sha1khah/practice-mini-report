"""Load the made-up telemetry and add a status column."""
from pathlib import Path

import pandas as pd

from mission.health import status

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "telemetry.csv"


def load_telemetry(path=DATA_PATH):
    df = pd.read_csv(path)
    df["status"] = [
        status(f, o, p)
        for f, o, p in zip(df["fuel_pct"], df["oxygen_pct"], df["power_kw"])
    ]
    return df
