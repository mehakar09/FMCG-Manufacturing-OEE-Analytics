"""
generate_defect_data.py
------------------------------------
Generates defect_log.csv from production_log.csv.

For every production record with Rejected_Units > 0, the rejected
quantity is distributed across 1-3 realistic defect types.

The sum of Rejected_Qty for each Production_ID is guaranteed to equal
Rejected_Units in production_log.csv.
"""

import os
import random
import pandas as pd

import config
from utils import generate_id, weighted_choice, save_csv

random.seed(config.RANDOM_SEED + 2)

INPUT_FILE = "../data/raw/production_log.csv"
OUTPUT_FOLDER = "../data/raw"


def get_defect_weights(sku_id):
    """
    Return SKU-dependent weights for defect types.
    """

    defect_types = [
        "Seal Failure",
        "Weight Variation",
        "Packaging Damage",
        "Broken Product",
        "Label Misalignment",
        "Dimension Variation"
    ]

    # Base weights
    weights = {
        "Seal Failure": 18,
        "Weight Variation": 18,
        "Packaging Damage": 20,
        "Broken Product": 15,
        "Label Misalignment": 17,
        "Dimension Variation": 12
    }

    # Product-specific tendencies.
    if sku_id == "SKU101":          # Wheat Flour
        weights["Weight Variation"] += 15
        weights["Seal Failure"] += 8

    elif sku_id == "SKU102":        # Potato Chips
        weights["Packaging Damage"] += 15
        weights["Seal Failure"] += 10

    elif sku_id == "SKU103":        # Instant Noodles
        weights["Broken Product"] += 12
        weights["Packaging Damage"] += 8

    elif sku_id == "SKU104":        # Biscuits
        weights["Broken Product"] += 18
        weights["Packaging Damage"] += 8

    elif sku_id == "SKU105":        # Hard Candy
        weights["Seal Failure"] += 12
        weights["Label Misalignment"] += 8

    return defect_types, [weights[d] for d in defect_types]


def choose_unique_defect_types(sku_id, count):
    """
    Select unique defect types while respecting SKU-specific weights.
    """

    defect_types, weights = get_defect_weights(sku_id)

    selected = []
    available_types = defect_types.copy()
    available_weights = weights.copy()

    for _ in range(min(count, len(available_types))):
        defect = weighted_choice(
            available_types,
            available_weights
        )

        selected.append(defect)

        index = available_types.index(defect)
        available_types.pop(index)
        available_weights.pop(index)

    return selected


def split_rejected_quantity(total_rejected, number_of_types):
    """
    Split rejected units into positive integer quantities whose
    sum exactly equals total_rejected.
    """

    if number_of_types == 1:
        return [total_rejected]

    cut_points = sorted(
        random.sample(
            range(1, total_rejected),
            number_of_types - 1
        )
    )

    points = [0] + cut_points + [total_rejected]

    return [
        points[i + 1] - points[i]
        for i in range(number_of_types)
    ]


def generate_defect_log(production_df):
    """
    Generate defect events for every production record containing rejects.
    """

    rows = []
    defect_number = 1

    rejected_records = production_df[
        production_df["Rejected_Units"] > 0
    ]

    for _, row in rejected_records.iterrows():

        rejected_units = int(row["Rejected_Units"])

        # Use multiple defect categories only when enough rejected units exist.
        max_types = min(3, rejected_units)

        if rejected_units <= 3:
            number_of_types = 1
        elif rejected_units <= 15:
            number_of_types = random.choice([1, 2])
        else:
            number_of_types = random.choices(
                [1, 2, 3],
                weights=[20, 50, 30],
                k=1
            )[0]

        number_of_types = min(number_of_types, max_types)

        selected_defects = choose_unique_defect_types(
            row["SKU_ID"],
            number_of_types
        )

        quantities = split_rejected_quantity(
            rejected_units,
            number_of_types
        )

        for defect_type, rejected_qty in zip(
            selected_defects,
            quantities
        ):
            rows.append({
                "Defect_ID": generate_id(
                    "Q",
                    defect_number
                ),
                "Production_ID": row["Production_ID"],
                "Date": row["Date"],
                "Shift_ID": row["Shift_ID"],
                "Line_ID": row["Line_ID"],
                "SKU_ID": row["SKU_ID"],
                "Defect_Type": defect_type,
                "Rejected_Qty": rejected_qty
            })

            defect_number += 1

    return pd.DataFrame(rows)


def validate_defect_log(production_df, defect_df):
    """
    Validate that defect quantities exactly reconcile with
    Rejected_Units in production_log.csv.
    """

    if defect_df.empty:
        if (production_df["Rejected_Units"] > 0).any():
            raise ValueError(
                "Production contains rejected units but defect log is empty."
            )
        return

    if (defect_df["Rejected_Qty"] <= 0).any():
        raise ValueError(
            "Every defect event must contain a positive rejected quantity."
        )

    valid_ids = set(production_df["Production_ID"])

    if not set(defect_df["Production_ID"]).issubset(valid_ids):
        raise ValueError(
            "Invalid Production_ID found in defect_log.csv."
        )

    production_rejects = (
        production_df[
            ["Production_ID", "Rejected_Units"]
        ]
        .set_index("Production_ID")["Rejected_Units"]
        .astype(int)
    )

    defect_totals = (
        defect_df
        .groupby("Production_ID")["Rejected_Qty"]
        .sum()
        .astype(int)
    )

    defect_totals = defect_totals.reindex(
        production_rejects.index,
        fill_value=0
    )

    mismatches = (
        defect_totals != production_rejects
    )

    if mismatches.any():
        bad_ids = mismatches[
            mismatches
        ].index.tolist()[:5]

        raise ValueError(
            "Defect quantities do not match Rejected_Units "
            f"for Production_ID(s): {bad_ids}"
        )


def main():

    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(
            "production_log.csv not found. "
            "Run generate_production_data.py first."
        )

    production_df = pd.read_csv(INPUT_FILE)

    defect_df = generate_defect_log(
        production_df
    )

    validate_defect_log(
        production_df,
        defect_df
    )

    save_csv(
        defect_df,
        OUTPUT_FOLDER,
        "defect_log.csv"
    )

    print()
    print("Defect events :", len(defect_df))

    if not defect_df.empty:
        print()
        print("Defect type distribution:")
        print(
            defect_df["Defect_Type"]
            .value_counts()
        )

        print()
        print("First five defect events:")
        print(defect_df.head())

        print()
        print(
            "Total rejected units reconciled :",
            int(defect_df["Rejected_Qty"].sum())
        )


if __name__ == "__main__":
    main()
