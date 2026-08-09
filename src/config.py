"""
==========================================================
FMCG Manufacturing Production & OEE Analytics
Configuration File
==========================================================

This file contains all project constants.

Changing values here automatically updates the entire
simulation.
"""

from datetime import datetime

# ==========================================================
# PROJECT INFORMATION
# ==========================================================

PROJECT_NAME = "FMCG Manufacturing Production & OEE Analytics"

RANDOM_SEED = 42


# ==========================================================
# SIMULATION PERIOD
# ==========================================================

START_DATE = datetime(2024, 1, 1)

END_DATE = datetime(2024, 6, 30)


# ==========================================================
# FACTORY CONFIGURATION
# ==========================================================

NUM_LINES = 8

SHIFT_DURATION_MIN = 480


# ==========================================================
# SHIFTS
# ==========================================================

SHIFTS = {
    "A": {
        "start": "06:00",
        "end": "14:00"
    },

    "B": {
        "start": "14:00",
        "end": "22:00"
    },

    "C": {
        "start": "22:00",
        "end": "06:00"
    }
}


# ==========================================================
# PRODUCTION LINES
# ==========================================================

LINES = {

    "L01": {
        "name": "Line 1",
        "rated_capacity": 9000,
        "machine_age": 2,
        "oee_target": 85
    },

    "L02": {
        "name": "Line 2",
        "rated_capacity": 8800,
        "machine_age": 3,
        "oee_target": 85
    },

    "L03": {
        "name": "Line 3",
        "rated_capacity": 7600,
        "machine_age": 7,
        "oee_target": 85
    },

    "L04": {
        "name": "Line 4",
        "rated_capacity": 7400,
        "machine_age": 5,
        "oee_target": 85
    },

    "L05": {
        "name": "Line 5",
        "rated_capacity": 6900,
        "machine_age": 4,
        "oee_target": 85
    },

    "L06": {
        "name": "Line 6",
        "rated_capacity": 6600,
        "machine_age": 6,
        "oee_target": 85
    },

    "L07": {
        "name": "Line 7",
        "rated_capacity": 6000,
        "machine_age": 8,
        "oee_target": 85
    },

    "L08": {
        "name": "Flexible Line",
        "rated_capacity": 6200,
        "machine_age": 3,
        "oee_target": 85
    }

}


# ==========================================================
# PRODUCTS
# ==========================================================

PRODUCTS = {

    "SKU101": {

        "name": "Wheat Flour",

        "category": "Staples",

        "ideal_cycle_time": 3.5,

        "target_quality": 99.2

    },

    "SKU102": {

        "name": "Potato Chips",

        "category": "Snacks",

        "ideal_cycle_time": 5.5,

        "target_quality": 98.3

    },

    "SKU103": {

        "name": "Instant Noodles",

        "category": "Ready To Eat",

        "ideal_cycle_time": 6.8,

        "target_quality": 98.0

    },

    "SKU104": {

        "name": "Biscuits",

        "category": "Bakery",

        "ideal_cycle_time": 5.2,

        "target_quality": 98.8

    },

    "SKU105": {

        "name": "Hard Candy",

        "category": "Confectionery",

        "ideal_cycle_time": 4.8,

        "target_quality": 97.8

    }

}


# ==========================================================
# PLANNED DOWNTIME
# ==========================================================

PLANNED_DOWNTIME = [

    "Cleaning",

    "Changeover",

    "Preventive Maintenance",

    "Quality Inspection"

]


# ==========================================================
# UNPLANNED DOWNTIME
# ==========================================================

UNPLANNED_DOWNTIME = [

    "Mechanical Breakdown",

    "Material Jam",

    "Electrical Failure",

    "Sensor Failure",

    "Utility Failure",

    "Packaging Failure"

]


# ==========================================================
# DEFECT TYPES
# ==========================================================

DEFECT_TYPES = [

    "Seal Failure",

    "Weight Variation",

    "Packaging Damage",

    "Broken Product",

    "Label Misalignment",

    "Dimension Variation"

]
# ==========================================================
# LINE TO PRODUCT MAPPING
# ==========================================================

LINE_PRODUCT_MAPPING = {

    "L01": ["SKU101"],

    "L02": ["SKU101"],

    "L03": ["SKU102"],

    "L04": ["SKU102"],

    "L05": ["SKU103"],

    "L06": ["SKU104"],

    "L07": ["SKU105"],

    "L08": [
        "SKU101",
        "SKU102",
        "SKU103",
        "SKU104",
        "SKU105"
    ]
}