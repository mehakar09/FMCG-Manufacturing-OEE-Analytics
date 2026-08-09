#  KPI Definitions

## Project

FMCG Manufacturing Production & OEE Analytics

---

# Purpose

This document defines every Key Performance Indicator (KPI) used throughout the project.

Each KPI includes:

- Definition
- Formula
- Unit
- Business Importance
- Interpretation

The objective is to ensure consistency across Excel calculations, Power BI dashboards, and project documentation.

---

# 1. Planned Production

## Definition

The quantity of products planned to be manufactured during a production shift.

## Unit

Units

## Source

Production Planning

## Business Importance

Represents the production target set before manufacturing begins.

---

# 2. Actual Production

## Definition

The total number of products manufactured during the production shift.

Actual Production includes both good and rejected products.

## Formula

Actual Production = Good Units + Rejected Units

## Unit

Units

## Business Importance

Used to measure production achievement and equipment performance.

---

# 3. Good Units

## Definition

Products that satisfy all quality requirements and are approved for dispatch.

## Unit

Units

## Business Importance

Represents the usable production output.

---

# 4. Rejected Units

## Definition

Products rejected during quality inspection.

## Unit

Units

## Business Importance

Measures quality loss during production.

---

# 5. Planned Production Time

## Definition

The total scheduled production time for a shift.

## Unit

Minutes

Example

480 minutes (8-hour shift)

---

# 6. Planned Downtime

## Definition

Downtime intentionally scheduled by production management.

Examples

• Cleaning

• Changeover

• Preventive Maintenance

• Quality Inspection

## Business Importance

Necessary manufacturing activity.

Normally excluded from performance evaluation.

---

# 7. Unplanned Downtime

## Definition

Unexpected production interruptions.

Examples

• Machine Breakdown

• Material Jam

• Electrical Failure

• Sensor Failure

• Utility Failure

## Business Importance

Directly reduces production capacity and equipment availability.

---

# 8. Run Time

## Definition

Time during which the production line is actively manufacturing products.

## Formula

Run Time = Planned Production Time − Unplanned Downtime

## Unit

Minutes

---

# 9. Availability

## Definition

Measures how much of the planned production time the equipment was actually available for production.

## Formula

Availability = Run Time / Planned Production Time

## Unit

Percentage (%)

## Interpretation

Higher Availability indicates lower production loss due to equipment downtime.

---

# 10. Ideal Cycle Time

## Definition

Minimum theoretical time required to manufacture one unit.

## Unit

Seconds per Unit

## Business Importance

Represents the benchmark production speed.

---

# 11. Actual Cycle Time

## Definition

Actual average time required to manufacture one unit.

## Unit

Seconds per Unit

## Interpretation

Higher Actual Cycle Time indicates slower production.

---

# 12. Performance

## Definition

Measures how efficiently the equipment operated while it was running.

## Formula

Performance = (Ideal Cycle Time × Total Count) / Run Time

## Unit

Percentage (%)

## Interpretation

A lower value indicates speed losses during production.

---

# 13. Quality

## Definition

Measures the percentage of manufactured products that satisfy quality requirements.

## Formula

Quality = Good Units / Total Produced Units

## Unit

Percentage (%)

## Interpretation

Higher Quality indicates fewer production defects.

---

# 14. Overall Equipment Effectiveness (OEE)

## Definition

Measures overall manufacturing effectiveness.

## Formula

OEE = Availability × Performance × Quality

## Unit

Percentage (%)

## Typical Interpretation

Below 60%

Needs Immediate Improvement

60–75%

Poor

75–85%

Average

85%+

World-Class Manufacturing

---

# 15. Production Target Achievement

## Definition

Measures how much of the planned production target was achieved.

## Formula

Production Target Achievement = Actual Production / Planned Production

## Unit

Percentage (%)

## Interpretation

100%

Target achieved

Below 100%

Production shortfall

Above 100%

Production exceeded target

---

# 16. Rated Capacity

## Definition

Maximum production quantity that a production line can manufacture under ideal operating conditions.

## Unit

Units

---

# 17. Capacity Utilization

## Definition

Measures how effectively the available production capacity is being utilized.

## Formula

Capacity Utilization = Actual Production / Rated Capacity

## Unit

Percentage (%)

## Interpretation

Higher utilization indicates better use of manufacturing resources.

---

# 18. Defect Rate

## Definition

Percentage of produced units rejected during quality inspection.

## Formula

Defect Rate = Rejected Units / Total Produced Units

## Unit

Percentage (%)

## Interpretation

Lower Defect Rate indicates better manufacturing quality.

---

# 19. Throughput

## Definition

Number of products manufactured per unit time.

## Formula

Throughput = Actual Production / Run Time

## Unit

Units per Minute

## Business Importance

Represents production speed.

---

# 20. Downtime Percentage

## Definition

Percentage of production time lost due to unplanned downtime.

## Formula

Downtime Percentage = Unplanned Downtime / Planned Production Time

## Unit

Percentage (%)

---

# 21. Changeover Time

## Definition

Time required to switch production from one product to another.

## Unit

Minutes

## Business Importance

High changeover time reduces manufacturing flexibility.

---

# 22. Bottleneck

## Definition

The production line or process that limits the overall production capacity.

## Identification Criteria

High Capacity Utilization

High Cycle Time

Low OEE

High Downtime

Repeated Production Shortfalls

---

# 23. Pareto Analysis

## Definition

Analytical technique used to identify the few causes responsible for most operational losses.

## Principle

Approximately 80% of production losses are often caused by 20% of failure categories.

## Application

Downtime Analysis

Quality Defects

Machine Failures

---

# 24. Root Cause Analysis

## Definition

Structured process used to identify the fundamental cause of a manufacturing problem.

## Techniques Used

Fishbone Diagram

5 Why Analysis

Pareto Analysis

---

# 25. Business Impact Estimation

## Definition

Estimated operational improvement achieved after reducing production losses.

Examples

Recovered Production

Reduced Downtime

Reduced Defects

Improved OEE

Estimated Financial Opportunity

Business impact values shown in this project are illustrative estimates based on simulated production data and clearly stated assumptions.

---

# KPI Relationships

Production

↓

Availability

↓

Performance

↓

Quality

↓

OEE

↓

Business Improvement

---

# Dashboard KPIs

The Power BI dashboard will display

• Availability

• Performance

• Quality

• OEE

• Planned Production

• Actual Production

• Production Target Achievement

• Capacity Utilization

• Defect Rate

• Throughput

• Downtime Percentage

• Top Downtime Causes

• Top Defect Categories

• Bottleneck Line

These KPIs collectively provide production managers with a complete operational overview of the manufacturing plant.
