"""
Generate Master Tables

This script creates:

1. line_master.csv
2. sku_master.csv
3. shift_master.csv
"""

import os
import pandas as pd
import config


# ==========================================================
# Create output folder
# ==========================================================

OUTPUT_FOLDER = "../data/raw"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# ==========================================================
# Generate Line Master
# ==========================================================

def generate_line_master():

    rows = []

    for line_id, line in config.LINES.items():

        rows.append({

            "Line_ID": line_id,
            "Line_Name": line["name"],
            "Rated_Capacity": line["rated_capacity"],
            "Machine_Age_Years": line["machine_age"],
            "Target_OEE": line["oee_target"]

        })

    df = pd.DataFrame(rows)

    df.to_csv(
        os.path.join(OUTPUT_FOLDER, "line_master.csv"),
        index=False
    )

    print("line_master.csv generated")

    return df


# ==========================================================
# Generate SKU Master
# ==========================================================

def generate_sku_master():

    rows = []

    for sku_id, sku in config.PRODUCTS.items():

        rows.append({

            "SKU_ID": sku_id,
            "Product_Name": sku["name"],
            "Category": sku["category"],
            "Ideal_Cycle_Time_Sec": sku["ideal_cycle_time"],
            "Target_Quality_Percent": sku["target_quality"]

        })

    df = pd.DataFrame(rows)

    df.to_csv(
        os.path.join(OUTPUT_FOLDER, "sku_master.csv"),
        index=False
    )

    print("sku_master.csv generated")

    return df


# ==========================================================
# Generate Shift Master
# ==========================================================

def generate_shift_master():

    rows = []

    for shift_id, shift in config.SHIFTS.items():

        rows.append({

            "Shift_ID": shift_id,
            "Start_Time": shift["start"],
            "End_Time": shift["end"],
            "Duration_Min": config.SHIFT_DURATION_MIN

        })

    df = pd.DataFrame(rows)

    df.to_csv(
        os.path.join(OUTPUT_FOLDER, "shift_master.csv"),
        index=False
    )

    print("shift_master.csv generated")

    return df


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    print("=" * 50)
    print("Generating Master Tables")
    print("=" * 50)

    generate_line_master()

    generate_sku_master()

    generate_shift_master()

    print()
    print(" All master tables generated successfully.")