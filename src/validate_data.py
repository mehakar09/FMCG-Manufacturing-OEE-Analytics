"""
validate_data.py
------------------------------------
Validates all generated manufacturing datasets before analytics.

Checks:
- Required files and columns
- Unique IDs
- Foreign-key relationships
- Production arithmetic
- Runtime / downtime consistency
- Downtime reconciliation
- Defect reconciliation
- KPI sanity
"""

import os
import pandas as pd

RAW_FOLDER = "../data/raw"
PROCESSED_FOLDER = "../data/processed"

FILES = {
    "line": os.path.join(RAW_FOLDER, "line_master.csv"),
    "sku": os.path.join(RAW_FOLDER, "sku_master.csv"),
    "shift": os.path.join(RAW_FOLDER, "shift_master.csv"),
    "production": os.path.join(RAW_FOLDER, "production_log.csv"),
    "downtime": os.path.join(RAW_FOLDER, "downtime_log.csv"),
    "defect": os.path.join(RAW_FOLDER, "defect_log.csv"),
    "kpi": os.path.join(PROCESSED_FOLDER, "production_kpis.csv"),
}


def require_files():
    missing = [name for name, path in FILES.items() if not os.path.exists(path)]
    if missing:
        raise FileNotFoundError(
            "Missing dataset(s): " + ", ".join(missing)
        )


def require_columns(df, required, dataset_name):
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(
            f"{dataset_name} is missing columns: {missing}"
        )


def validate_master_tables(line_df, sku_df, shift_df):
    require_columns(
        line_df,
        ["Line_ID", "Rated_Capacity"],
        "line_master.csv"
    )
    require_columns(
        sku_df,
        ["SKU_ID", "Ideal_Cycle_Time_Sec"],
        "sku_master.csv"
    )
    require_columns(
        shift_df,
        ["Shift_ID", "Duration_Min"],
        "shift_master.csv"
    )

    if line_df["Line_ID"].duplicated().any():
        raise ValueError("Duplicate Line_ID found.")

    if sku_df["SKU_ID"].duplicated().any():
        raise ValueError("Duplicate SKU_ID found.")

    if shift_df["Shift_ID"].duplicated().any():
        raise ValueError("Duplicate Shift_ID found.")

    if (line_df["Rated_Capacity"] <= 0).any():
        raise ValueError("Rated_Capacity must be positive.")

    if (sku_df["Ideal_Cycle_Time_Sec"] <= 0).any():
        raise ValueError("Ideal_Cycle_Time_Sec must be positive.")

    print("✓ Master table validation passed")


def validate_production(production_df, line_df, sku_df, shift_df):
    required = [
        "Production_ID", "Date", "Shift_ID", "Line_ID", "SKU_ID",
        "Planned_Production_Time_Min", "Planned_Downtime_Min",
        "Unplanned_Downtime_Min", "Run_Time_Min", "Planned_Qty",
        "Rated_Capacity", "Ideal_Cycle_Time_Sec", "Theoretical_Output",
        "Actual_Production", "Good_Units", "Rejected_Units"
    ]
    require_columns(production_df, required, "production_log.csv")

    if production_df["Production_ID"].duplicated().any():
        raise ValueError("Duplicate Production_ID found.")

    if not set(production_df["Line_ID"]).issubset(set(line_df["Line_ID"])):
        raise ValueError("Invalid Line_ID found in production_log.csv.")

    if not set(production_df["SKU_ID"]).issubset(set(sku_df["SKU_ID"])):
        raise ValueError("Invalid SKU_ID found in production_log.csv.")

    if not set(production_df["Shift_ID"]).issubset(set(shift_df["Shift_ID"])):
        raise ValueError("Invalid Shift_ID found in production_log.csv.")

    numeric_nonnegative = [
        "Planned_Downtime_Min", "Unplanned_Downtime_Min", "Run_Time_Min",
        "Planned_Qty", "Rated_Capacity", "Theoretical_Output",
        "Actual_Production", "Good_Units", "Rejected_Units"
    ]

    for column in numeric_nonnegative:
        if (production_df[column] < 0).any():
            raise ValueError(f"{column} contains negative values.")

    expected_runtime = (
        production_df["Planned_Production_Time_Min"]
        - production_df["Planned_Downtime_Min"]
        - production_df["Unplanned_Downtime_Min"]
    ).clip(lower=0)

    if not (production_df["Run_Time_Min"] == expected_runtime).all():
        raise ValueError("Run time does not reconcile with downtime.")

    if not (
        production_df["Good_Units"] + production_df["Rejected_Units"]
        == production_df["Actual_Production"]
    ).all():
        raise ValueError(
            "Good_Units + Rejected_Units does not equal Actual_Production."
        )

    if (production_df["Actual_Production"] > production_df["Theoretical_Output"]).any():
        raise ValueError(
            "Actual_Production exceeds Theoretical_Output."
        )

    print("✓ Production validation passed")


def validate_downtime(production_df, downtime_df):
    required = [
        "Downtime_ID", "Production_ID", "Date", "Shift_ID", "Line_ID",
        "Downtime_Category", "Downtime_Reason", "Duration_Min"
    ]
    require_columns(downtime_df, required, "downtime_log.csv")

    if downtime_df["Downtime_ID"].duplicated().any():
        raise ValueError("Duplicate Downtime_ID found.")

    if not set(downtime_df["Production_ID"]).issubset(
        set(production_df["Production_ID"])
    ):
        raise ValueError("Invalid Production_ID in downtime_log.csv.")

    if (downtime_df["Duration_Min"] <= 0).any():
        raise ValueError("Downtime duration must be positive.")

    actual = downtime_df.groupby("Production_ID")["Duration_Min"].sum()

    expected = production_df.set_index("Production_ID")[
        "Unplanned_Downtime_Min"
    ]

    actual = actual.reindex(expected.index, fill_value=0).astype(int)
    expected = expected.astype(int)

    if not actual.equals(expected):
        raise ValueError(
            "Downtime totals do not match Unplanned_Downtime_Min."
        )

    print("✓ Downtime validation passed")


def validate_defects(production_df, defect_df):
    required = [
        "Defect_ID", "Production_ID", "Date", "Shift_ID", "Line_ID",
        "SKU_ID", "Defect_Type", "Rejected_Qty"
    ]
    require_columns(defect_df, required, "defect_log.csv")

    if defect_df["Defect_ID"].duplicated().any():
        raise ValueError("Duplicate Defect_ID found.")

    if not set(defect_df["Production_ID"]).issubset(
        set(production_df["Production_ID"])
    ):
        raise ValueError("Invalid Production_ID in defect_log.csv.")

    if (defect_df["Rejected_Qty"] <= 0).any():
        raise ValueError("Rejected_Qty must be positive.")

    actual = defect_df.groupby("Production_ID")["Rejected_Qty"].sum()

    expected = production_df.set_index("Production_ID")["Rejected_Units"]

    actual = actual.reindex(expected.index, fill_value=0).astype(int)
    expected = expected.astype(int)

    if not actual.equals(expected):
        raise ValueError(
            "Defect totals do not match Rejected_Units."
        )

    print("✓ Defect validation passed")


def validate_kpis(kpi_df, production_df):
    required = [
        "Production_ID", "Availability_Pct", "Performance_Pct",
        "Quality_Pct", "OEE_Pct",
        "Production_Target_Attainment_Pct",
        "Capacity_Utilization_Pct", "Defect_Rate_Pct",
        "Throughput_Good_Units_Per_Hour"
    ]
    require_columns(kpi_df, required, "production_kpis.csv")

    if len(kpi_df) != len(production_df):
        raise ValueError(
            "KPI row count does not match production row count."
        )

    if kpi_df["Production_ID"].duplicated().any():
        raise ValueError("Duplicate Production_ID in KPI dataset.")

    if set(kpi_df["Production_ID"]) != set(production_df["Production_ID"]):
        raise ValueError(
            "Production_ID mismatch between KPI and production datasets."
        )

    bounded = [
        "Availability_Pct", "Performance_Pct", "Quality_Pct",
        "OEE_Pct", "Capacity_Utilization_Pct", "Defect_Rate_Pct"
    ]

    for column in bounded:
        if ((kpi_df[column] < 0) | (kpi_df[column] > 100.01)).any():
            raise ValueError(
                f"{column} contains values outside 0-100%."
            )

    if (kpi_df["Production_Target_Attainment_Pct"] < 0).any():
        raise ValueError("Target attainment cannot be negative.")

    if (kpi_df["Throughput_Good_Units_Per_Hour"] < 0).any():
        raise ValueError("Throughput cannot be negative.")

    print("✓ KPI validation passed")


def main():
    print("=" * 55)
    print("MANUFACTURING DATA VALIDATION")
    print("=" * 55)

    require_files()

    line_df = pd.read_csv(FILES["line"])
    sku_df = pd.read_csv(FILES["sku"])
    shift_df = pd.read_csv(FILES["shift"])
    production_df = pd.read_csv(FILES["production"])
    downtime_df = pd.read_csv(FILES["downtime"])
    defect_df = pd.read_csv(FILES["defect"])
    kpi_df = pd.read_csv(FILES["kpi"])

    validate_master_tables(line_df, sku_df, shift_df)
    validate_production(production_df, line_df, sku_df, shift_df)
    validate_downtime(production_df, downtime_df)
    validate_defects(production_df, defect_df)
    validate_kpis(kpi_df, production_df)

    print()
    print("=" * 55)
    print("✓ ALL DATASETS VALIDATED SUCCESSFULLY")
    print("=" * 55)
    print(f"Production records : {len(production_df)}")
    print(f"Downtime events    : {len(downtime_df)}")
    print(f"Defect events      : {len(defect_df)}")
    print(f"KPI records        : {len(kpi_df)}")


if __name__ == "__main__":
    main()
