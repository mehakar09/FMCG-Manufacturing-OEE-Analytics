# Manufacturing Data Model

This document defines every table used in the project.

---

# 1. Production Log

Stores one production record for every production line and every shift.

Primary Key

Production_ID

Columns

Production_ID

Date

Shift_ID

Line_ID

SKU_ID

Planned_Production_Time_Min

Run_Time_Min

Planned_Production_Qty

Actual_Production_Qty

Good_Units

Rejected_Units

Rated_Capacity

Ideal_Cycle_Time

Actual_Cycle_Time

Planned_Downtime_Min

Unplanned_Downtime_Min

---

Purpose

This is the central table.

Almost every KPI will be calculated from this table.

---

# 2. Downtime Log

Stores every downtime event.

Primary Key

Downtime_ID

Foreign Key

Production_ID

Columns

Downtime_ID

Production_ID

Date

Line_ID

Shift_ID

Downtime_Category

Downtime_Reason

Duration_Min

---

Purpose

Used for

Pareto Analysis

Downtime Trends

Availability Analysis

---

# 3. Defect Log

Stores every quality defect event.

Primary Key

Defect_ID

Foreign Key

Production_ID

Columns

Defect_ID

Production_ID

Date

Shift_ID

Line_ID

SKU_ID

Defect_Type

Rejected_Quantity

---

Purpose

Used for

Quality Analysis

Pareto Analysis

Defect Trends

---

# 4. Line Master

Stores production line information.

Primary Key

Line_ID

Columns

Line_ID

Line_Name

Rated_Capacity

Ideal_OEE_Target

Machine_Age

Maintenance_Category

---

Purpose

Provides information about every production line.

---

# 5. SKU Master

Stores product information.

Primary Key

SKU_ID

Columns

SKU_ID

Product_Name

Category

Ideal_Cycle_Time

Target_Quality

---

Purpose

Provides product information.

---

# 6. Shift Master

Stores shift information.

Primary Key

Shift_ID

Columns

Shift_ID

Shift_Name

Start_Time

End_Time

Shift_Duration

---

Purpose

Provides shift details.