"""
generate_production_data.py
Generates the final production_log.csv for the FMCG Manufacturing OEE project.
"""

import random
from datetime import timedelta
import pandas as pd

import config
from utils import generate_id, save_csv

random.seed(config.RANDOM_SEED)

OUTPUT_FOLDER = "../data/raw"


def generate_dates():
    dates = []
    current = config.START_DATE
    while current <= config.END_DATE:
        dates.append(current)
        current += timedelta(days=1)
    return dates


def assign_sku(line_id):
    return random.choice(config.LINE_PRODUCT_MAPPING[line_id])


def generate_planned_downtime():
    cleaning = random.randint(10, 20)
    changeover = random.randint(0, 20)
    inspection = random.randint(0, 10)
    return cleaning + changeover + inspection


def generate_unplanned_downtime(line_id, sku_id):
    """Generate aggregate unplanned downtime minutes for one shift."""
    machine_age = config.LINES[line_id]["machine_age"]

    event_probability = 0.12

    if machine_age >= 7:
        event_probability += 0.06
    elif machine_age >= 5:
        event_probability += 0.03

    if sku_id == "SKU102":
        event_probability += 0.03
    elif sku_id == "SKU103":
        event_probability += 0.02
    elif sku_id == "SKU104":
        event_probability += 0.01

    event_probability = min(event_probability, 0.35)

    if random.random() >= event_probability:
        return 0

    return random.randint(5, 40)


def generate_performance_factor(line_id, shift_id):
    """Generate operating-speed efficiency without allowing >100% performance."""
    machine_age = config.LINES[line_id]["machine_age"]

    if machine_age <= 3:
        low, high = 0.95, 0.99
    elif machine_age <= 6:
        low, high = 0.92, 0.98
    else:
        low, high = 0.89, 0.96

    # Small night-shift variability; deliberately modest.
    if shift_id == "C":
        low -= 0.01
        high -= 0.005

    return random.uniform(max(low, 0.85), min(high, 0.995))


def generate_quality_factor(sku_id):
    """Generate quality close to the SKU's configured quality target."""
    target = config.PRODUCTS[sku_id]["target_quality"] / 100.0
    low = max(0.95, target - 0.010)
    high = min(0.999, target + 0.002)
    return random.uniform(low, high)


def calculate_planned_qty(rated_capacity):
    """
    Rated_Capacity is treated as the line's nominal full-shift output.
    Planned quantity is a realistic fraction of that capacity.
    """
    return int(round(rated_capacity * random.uniform(0.90, 0.98)))


def calculate_theoretical_output(runtime_min, ideal_cycle_time_sec, rated_capacity):
    """
    Maximum output possible during actual runtime.

    The cycle-time result is capped by the line's rated full-shift capacity
    scaled to runtime, so the two capacity concepts remain consistent.
    """
    cycle_based_output = (runtime_min * 60) / ideal_cycle_time_sec
    runtime_capacity = rated_capacity * (runtime_min / config.SHIFT_DURATION_MIN)

    return int(round(min(cycle_based_output, runtime_capacity)))


def generate_production_records():
    rows = []
    production_number = 1

    for date in generate_dates():
        for shift_id in config.SHIFTS:
            for line_id, line in config.LINES.items():

                sku_id = assign_sku(line_id)

                planned_time = config.SHIFT_DURATION_MIN
                planned_downtime = generate_planned_downtime()
                unplanned_downtime = generate_unplanned_downtime(
                    line_id, sku_id
                )

                runtime = max(
                    planned_time
                    - planned_downtime
                    - unplanned_downtime,
                    0
                )

                rated_capacity = line["rated_capacity"]
                ideal_cycle_time = config.PRODUCTS[sku_id]["ideal_cycle_time"]

                planned_qty = calculate_planned_qty(rated_capacity)

                theoretical_output = calculate_theoretical_output(
                    runtime,
                    ideal_cycle_time,
                    rated_capacity
                )

                performance_factor = generate_performance_factor(
                    line_id,
                    shift_id
                )

                actual_production = int(
                    round(theoretical_output * performance_factor)
                )

                quality_factor = generate_quality_factor(sku_id)

                good_units = int(
                    round(actual_production * quality_factor)
                )
                good_units = min(good_units, actual_production)

                rejected_units = actual_production - good_units

                rows.append({
                    "Production_ID": generate_id("P", production_number),
                    "Date": date.strftime("%Y-%m-%d"),
                    "Shift_ID": shift_id,
                    "Line_ID": line_id,
                    "SKU_ID": sku_id,
                    "Planned_Production_Time_Min": planned_time,
                    "Planned_Downtime_Min": planned_downtime,
                    "Unplanned_Downtime_Min": unplanned_downtime,
                    "Run_Time_Min": runtime,
                    "Planned_Qty": planned_qty,
                    "Rated_Capacity": rated_capacity,
                    "Ideal_Cycle_Time_Sec": ideal_cycle_time,
                    "Theoretical_Output": theoretical_output,
                    "Actual_Production": actual_production,
                    "Good_Units": good_units,
                    "Rejected_Units": rejected_units
                })

                production_number += 1

    return pd.DataFrame(rows)


def validate_before_save(df):
    required_columns = [
        "Production_ID",
        "Actual_Production",
        "Good_Units",
        "Rejected_Units"
    ]

    missing = [column for column in required_columns if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    if not (
        df["Good_Units"] + df["Rejected_Units"]
        == df["Actual_Production"]
    ).all():
        raise ValueError(
            "Good_Units + Rejected_Units must equal Actual_Production."
        )

    if (df["Run_Time_Min"] < 0).any():
        raise ValueError("Run_Time_Min cannot be negative.")

    if (df["Actual_Production"] > df["Theoretical_Output"]).any():
        raise ValueError(
            "Actual_Production cannot exceed Theoretical_Output."
        )


def main():
    print("Generating final production log...")

    production_df = generate_production_records()
    validate_before_save(production_df)

    save_csv(
        production_df,
        OUTPUT_FOLDER,
        "production_log.csv"
    )

    print()
    print("Total Records :", len(production_df))
    print("Total Columns :", len(production_df.columns))
    print()
    print("Columns:")
    print(production_df.columns.tolist())
    print()
    print("First five records:")
    print(production_df.head().to_string(index=False))


if __name__ == "__main__":
    main()