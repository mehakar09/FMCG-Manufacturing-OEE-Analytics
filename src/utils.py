"""
==========================================================
Utility Functions
FMCG Manufacturing Production & OEE Analytics
==========================================================

This module contains reusable helper functions used across
the entire project.

Author: Mehak Arora
"""

import os
import random
import string
import pandas as pd


# ==========================================================
# ID GENERATOR
# ==========================================================

def generate_id(prefix: str, number: int) -> str:
    """
    Generate formatted IDs.

    Example:
        generate_id("P",1)
        -> P000001
    """

    return f"{prefix}{number:06d}"


# ==========================================================
# RANDOM FLOAT
# ==========================================================

def random_float(min_value, max_value, decimals=2):
    """
    Generate a random float.

    Example

    random_float(0.8,0.95)

    """

    return round(random.uniform(min_value, max_value), decimals)


# ==========================================================
# WEIGHTED RANDOM CHOICE
# ==========================================================

def weighted_choice(items, weights):
    """
    Select one item based on weights.

    Example

    weighted_choice(
        ["Mechanical","Electrical"],
        [70,30]
    )

    """

    return random.choices(items, weights=weights, k=1)[0]


# ==========================================================
# RANDOM BOOLEAN
# ==========================================================

def probability(prob):
    """
    Returns True with probability = prob.

    Example

    probability(0.15)

    gives

    15% chance

    """

    return random.random() < prob


# ==========================================================
# SAVE DATAFRAME
# ==========================================================

def save_csv(df: pd.DataFrame,
             folder: str,
             filename: str):
    """
    Save dataframe as csv.
    """

    os.makedirs(folder, exist_ok=True)

    filepath = os.path.join(folder, filename)

    df.to_csv(filepath, index=False)

    print(f"✓ Saved {filename}")


# ==========================================================
# PRINT TITLE
# ==========================================================

def print_title(title):
    """
    Nice console heading.
    """

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ==========================================================
# DATAFRAME SUMMARY
# ==========================================================

def dataframe_summary(df):
    """
    Print dataframe information.
    """

    print()

    print("Rows :", len(df))

    print("Columns :", len(df.columns))

    print()

    print(df.head())