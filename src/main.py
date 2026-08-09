"""
main.py
------------------------------------
Runs the complete FMCG Manufacturing OEE Analytics pipeline.

Run:
    python main.py
"""

import subprocess
import sys


PIPELINE = [
    "generate_master_data.py",
    "generate_production_data.py",
    "generate_downtime_data.py",
    "generate_defect_data.py",
    "calculate_kpis.py",
    "validate_data.py"
]


def run_pipeline():

    print("=" * 65)
    print("FMCG MANUFACTURING OEE ANALYTICS - DATA PIPELINE")
    print("=" * 65)

    for step_number, script in enumerate(PIPELINE, start=1):

        print()
        print("=" * 65)
        print(f"STEP {step_number}: {script}")
        print("=" * 65)

        result = subprocess.run(
            [sys.executable, script]
        )

        if result.returncode != 0:
            print()
            print("=" * 65)
            print(f"PIPELINE FAILED: {script}")
            print("=" * 65)

            sys.exit(result.returncode)

    print()
    print("=" * 65)
    print("✓ COMPLETE DATA PIPELINE FINISHED SUCCESSFULLY")
    print("=" * 65)

    print()
    print("Generated datasets:")

    print("  data/raw/line_master.csv")
    print("  data/raw/sku_master.csv")
    print("  data/raw/shift_master.csv")
    print("  data/raw/production_log.csv")
    print("  data/raw/downtime_log.csv")
    print("  data/raw/defect_log.csv")
    print("  data/processed/production_kpis.csv")

    print()
    print("Python backend complete.")
    print("Dataset is ready for analytics.")


if __name__ == "__main__":
    run_pipeline()