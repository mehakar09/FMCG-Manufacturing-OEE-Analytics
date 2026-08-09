"""
calculate_kpis.py
------------------------------------
Calculates manufacturing KPIs from production_log.csv and exports
production_kpis.csv to data/processed/.

KPIs:
- Availability
- Performance
- Quality
- OEE
- Production Target Attainment
- Capacity Utilization
- Defect Rate
- Throughput (good units per run hour)
"""

import os
import pandas as pd

INPUT_FILE = "../data/raw/production_log.csv"
OUTPUT_FOLDER = "../data/processed"
OUTPUT_FILE = "production_kpis.csv"


def safe_divide(numerator, denominator):
    """Vectorized division that returns 0 when denominator is 0."""
    result = numerator.div(denominator.where(denominator != 0))
    return result.fillna(0)


def calculate_kpis(production_df):
    """
    Calculate row-level manufacturing KPIs.

    Availability:
        Run Time / Planned Production Time

    Performance:
        (Ideal Cycle Time × Actual Production) / Run Time
        Cycle time is in seconds/unit, so Run Time is converted to seconds.

    Quality:
        Good Units / Actual Production

    OEE:
        Availability × Performance × Quality
    """

    df = production_df.copy()

    # Core OEE components (stored as decimal ratios first).
    df["Availability"] = safe_divide(
        df["Run_Time_Min"],
        df["Planned_Production_Time_Min"]
    )

    df["Performance"] = safe_divide(
        df["Ideal_Cycle_Time_Sec"] * df["Actual_Production"],
        df["Run_Time_Min"] * 60
    )

    df["Quality"] = safe_divide(
        df["Good_Units"],
        df["Actual_Production"]
    )

    df["OEE"] = (
        df["Availability"]
        * df["Performance"]
        * df["Quality"]
    )

    # Additional operations KPIs.
    df["Production_Target_Attainment"] = safe_divide(
        df["Actual_Production"],
        df["Planned_Qty"]
    )

    df["Capacity_Utilization"] = safe_divide(
        df["Actual_Production"],
        df["Rated_Capacity"]
    )

    df["Defect_Rate"] = safe_divide(
        df["Rejected_Units"],
        df["Actual_Production"]
    )

    run_hours = df["Run_Time_Min"] / 60

    df["Throughput_Good_Units_Per_Hour"] = safe_divide(
        df["Good_Units"],
        run_hours
    )

    # Convert ratio KPIs to percentages for easier Excel/Power BI use.
    percentage_columns = [
        "Availability",
        "Performance",
        "Quality",
        "OEE",
        "Production_Target_Attainment",
        "Capacity_Utilization",
        "Defect_Rate"
    ]

    for column in percentage_columns:
        df[column + "_Pct"] = (df[column] * 100).round(2)

    # Remove intermediate decimal-ratio columns.
    df.drop(columns=percentage_columns, inplace=True)

    df["Throughput_Good_Units_Per_Hour"] = (
        df["Throughput_Good_Units_Per_Hour"].round(2)
    )

    return df


def validate_kpis(df):
    """Basic KPI sanity checks before export."""

    bounded_columns = [
        "Availability_Pct",
        "Performance_Pct",
        "Quality_Pct",
        "OEE_Pct",
        "Capacity_Utilization_Pct",
        "Defect_Rate_Pct"
    ]

    for column in bounded_columns:
        if ((df[column] < 0) | (df[column] > 100.01)).any():
            raise ValueError(
                f"{column} contains values outside the expected 0-100% range."
            )

    # Target attainment may exceed 100% in a real factory, so it is not
    # artificially capped. Negative values are still invalid.
    if (df["Production_Target_Attainment_Pct"] < 0).any():
        raise ValueError(
            "Production_Target_Attainment_Pct cannot be negative."
        )

    if (df["Throughput_Good_Units_Per_Hour"] < 0).any():
        raise ValueError("Throughput cannot be negative.")

    # Mathematical identity: OEE should equal A × P × Q.
    expected_oee = (
        df["Availability_Pct"] / 100
        * df["Performance_Pct"] / 100
        * df["Quality_Pct"] / 100
        * 100
    )

    difference = (
        df["OEE_Pct"] - expected_oee
    ).abs()

    if (difference > 0.05).any():
        raise ValueError(
            "OEE does not reconcile with Availability × Performance × Quality."
        )


def main():
    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(
            "production_log.csv not found. "
            "Run generate_production_data.py first."
        )

    production_df = pd.read_csv(INPUT_FILE)

    required_columns = [
        "Production_ID",
        "Planned_Production_Time_Min",
        "Run_Time_Min",
        "Ideal_Cycle_Time_Sec",
        "Planned_Qty",
        "Rated_Capacity",
        "Actual_Production",
        "Good_Units",
        "Rejected_Units"
    ]

    missing = [
        column
        for column in required_columns
        if column not in production_df.columns
    ]

    if missing:
        raise ValueError(
            f"production_log.csv is missing required columns: {missing}"
        )

    kpi_df = calculate_kpis(production_df)
    validate_kpis(kpi_df)

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    output_path = os.path.join(
        OUTPUT_FOLDER,
        OUTPUT_FILE
    )

    kpi_df.to_csv(output_path, index=False)

    print(f"✓ Saved {OUTPUT_FILE}")
    print()
    print("Total Records :", len(kpi_df))

    kpi_columns = [
        "Production_ID",
        "Availability_Pct",
        "Performance_Pct",
        "Quality_Pct",
        "OEE_Pct",
        "Production_Target_Attainment_Pct",
        "Capacity_Utilization_Pct",
        "Defect_Rate_Pct",
        "Throughput_Good_Units_Per_Hour"
    ]

    print()
    print("First five KPI records:")
    print(
        kpi_df[kpi_columns]
        .head()
        .to_string(index=False)
    )

    print()
    print("Overall KPI averages:")
    print(
        kpi_df[
            [
                "Availability_Pct",
                "Performance_Pct",
                "Quality_Pct",
                "OEE_Pct",
                "Production_Target_Attainment_Pct",
                "Capacity_Utilization_Pct",
                "Defect_Rate_Pct"
            ]
        ]
        .mean()
        .round(2)
    )


if __name__ == "__main__":
    main()
