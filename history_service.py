import pandas as pd
from datetime import datetime
import os

HISTORY_FILE = "history/mood_history.csv"


def save_mood(city, score):

    new_row = pd.DataFrame([
        {
            "timestamp": datetime.now(),
            "city": city,
            "mood_score": score
        }
    ])

    # Create file if it doesn't exist
    if not os.path.exists(HISTORY_FILE):

        os.makedirs("history", exist_ok=True)

        new_row.to_csv(
            HISTORY_FILE,
            index=False
        )

    else:

        new_row.to_csv(
            HISTORY_FILE,
            mode="a",
            header=False,
            index=False
        )


def load_history():

    if not os.path.exists(HISTORY_FILE):

        return pd.DataFrame(
            columns=[
                "timestamp",
                "city",
                "mood_score"
            ]
        )

    try:

        df = pd.read_csv(HISTORY_FILE)

        expected_columns = [
            "timestamp",
            "city",
            "mood_score"
        ]

        if not all(
            col in df.columns
            for col in expected_columns
        ):

            return pd.DataFrame(
                columns=expected_columns
            )

        return df

    except Exception:

        return pd.DataFrame(
            columns=[
                "timestamp",
                "city",
                "mood_score"
            ]
        )


def calculate_volatility(history_df):

    if history_df.empty:
        return {}

    volatility = {}

    grouped = history_df.groupby("city")

    for city, city_data in grouped:

        if len(city_data) < 2:

            volatility[city] = 0

        else:

            volatility[city] = round(
                city_data["mood_score"].std(),
                3
            )

    return volatility


def detect_spikes(history_df):

    if history_df.empty:
        return []

    alerts = []

    grouped = history_df.groupby("city")

    for city, city_data in grouped:

        city_data = city_data.sort_values(
            by="timestamp"
        )

        if len(city_data) < 2:
            continue

        latest = city_data.iloc[-1]["mood_score"]

        previous = city_data.iloc[-2]["mood_score"]

        change = latest - previous

        if abs(change) >= 0.5:

            alerts.append({
                "city": city,
                "previous": round(previous, 2),
                "latest": round(latest, 2),
                "change": round(change, 2)
            })

    return alerts