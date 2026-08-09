"""
generate_downtime_data.py
Generates downtime_log.csv from production_log.csv.
Only unplanned downtime events are stored here; aggregate planned downtime
already exists in production_log.csv.
"""

import os
import random
import pandas as pd
import config
from utils import generate_id, weighted_choice, save_csv

random.seed(config.RANDOM_SEED + 1)

INPUT_FILE = "../data/raw/production_log.csv"
OUTPUT_FOLDER = "../data/raw"


def choose_downtime_reason(line_id, sku_id):
    machine_age = config.LINES[line_id]["machine_age"]

    reasons = [
        "Mechanical Breakdown", "Material Jam", "Electrical Failure",
        "Sensor Failure", "Packaging Failure", "Utility Failure"
    ]

    weights = {
        "Mechanical Breakdown": 25,
        "Material Jam": 25,
        "Electrical Failure": 15,
        "Sensor Failure": 10,
        "Packaging Failure": 20,
        "Utility Failure": 5
    }

    # Machine age mainly affects machine-related failures.
    if machine_age >= 7:
        weights["Mechanical Breakdown"] += 12
        weights["Electrical Failure"] += 4
    elif machine_age >= 5:
        weights["Mechanical Breakdown"] += 6
        weights["Electrical Failure"] += 2

    # SKU-specific tendencies.
    if sku_id == "SKU101":          # Wheat Flour
        weights["Material Jam"] += 5
    elif sku_id == "SKU102":        # Potato Chips
        weights["Material Jam"] += 12
        weights["Packaging Failure"] += 8
    elif sku_id == "SKU103":        # Instant Noodles
        weights["Material Jam"] += 8
        weights["Packaging Failure"] += 6
    elif sku_id == "SKU104":        # Biscuits
        weights["Packaging Failure"] += 10
    elif sku_id == "SKU105":        # Hard Candy
        weights["Packaging Failure"] += 12
        weights["Sensor Failure"] += 3

    return weighted_choice(reasons, [weights[r] for r in reasons])


def generate_downtime_log(production_df):
    rows = []
    downtime_number = 1

    downtime_records = production_df[
        production_df["Unplanned_Downtime_Min"] > 0
    ]

    for _, row in downtime_records.iterrows():
        rows.append({
            "Downtime_ID": generate_id("D", downtime_number),
            "Production_ID": row["Production_ID"],
            "Date": row["Date"],
            "Shift_ID": row["Shift_ID"],
            "Line_ID": row["Line_ID"],
            "Downtime_Category": "Unplanned",
            "Downtime_Reason": choose_downtime_reason(
                row["Line_ID"], row["SKU_ID"]
            ),
            "Duration_Min": int(row["Unplanned_Downtime_Min"])
        })
        downtime_number += 1

    return pd.DataFrame(rows)


def validate_downtime_log(production_df, downtime_df):
    expected_events = int(
        (production_df["Unplanned_Downtime_Min"] > 0).sum()
    )

    if len(downtime_df) != expected_events:
        raise ValueError(
            "Downtime event count does not match production_log.csv."
        )

    if not downtime_df.empty:
        if (downtime_df["Duration_Min"] <= 0).any():
            raise ValueError("Downtime duration must be positive.")

        valid_ids = set(production_df["Production_ID"])
        if not set(downtime_df["Production_ID"]).issubset(valid_ids):
            raise ValueError("Invalid Production_ID in downtime log.")


def main():
    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(
            "production_log.csv not found. "
            "Run generate_production_data.py first."
        )

    production_df = pd.read_csv(INPUT_FILE)
    downtime_df = generate_downtime_log(production_df)
    validate_downtime_log(production_df, downtime_df)

    save_csv(downtime_df, OUTPUT_FOLDER, "downtime_log.csv")

    print()
    print("Unplanned downtime events :", len(downtime_df))

    if not downtime_df.empty:
        print("\nDowntime reason distribution:")
        print(downtime_df["Downtime_Reason"].value_counts())
        print("\nFirst five events:")
        print(downtime_df.head())


if __name__ == "__main__":
    main()
