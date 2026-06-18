import pandas as pd


def forecast_city_mood(history_df):

    if history_df.empty:
        return {}

    forecasts = {}

    grouped = history_df.groupby("city")

    for city, city_data in grouped:

        city_data = city_data.sort_values(
            by="timestamp"
        )

        scores = city_data[
            "mood_score"
        ].tolist()

        if len(scores) < 3:
            continue

        latest = scores[-1]

        trend = (
            scores[-1]
            - scores[-3]
        ) / 2

        predicted = round(
            latest + trend,
            2
        )

        forecasts[city] = {
            "current": round(latest, 2),
            "predicted": predicted,
            "change": round(
                predicted - latest,
                2
            )
        }

    return forecasts