# Engineering Decisions

This document explains the engineering decisions made while designing the manufacturing analytics project.

The purpose is to ensure that every modelling choice has a logical manufacturing justification.

---

# Decision 1

## Why was a fictional factory created?

Using synthetic data avoids confidentiality issues while allowing realistic manufacturing scenarios to be simulated.

This also allows complete control over production behaviour and operational conditions.

---

# Decision 2

## Why only 8 production lines?

Eight production lines provide sufficient operational complexity without making the dataset unnecessarily large.

The dataset remains realistic while still supporting bottleneck analysis, production comparison and dashboard visualization.

---

# Decision 3

## Why three shifts?

Three eight-hour shifts are commonly used in continuous manufacturing operations.

Using three shifts allows production performance to be compared across different working periods.

---

# Decision 4

## Why separate planned and unplanned downtime?

Planned downtime is necessary for manufacturing operations and should not always be treated as a production loss.

Unplanned downtime directly affects equipment availability and production efficiency.

Separating them allows Availability to be calculated more accurately.

---

# Decision 5

## Why use multiple products?

Different products require different production speeds and quality standards.

This creates realistic operational variation and allows comparisons across products.

---

# Decision 6

## Why generate synthetic production data?

Real manufacturing production data is confidential.

Synthetic data allows realistic scenarios to be created while maintaining complete flexibility for analysis.

---

# Decision 7

## Why use Excel?

Excel is widely used for production reporting, operational analysis and manufacturing MIS in many industries.

It provides strong analytical capabilities and supports rapid data exploration.

---

# Decision 8

## Why use Power BI?

Power BI provides interactive dashboards and enables production managers to monitor KPIs using dynamic visualizations.

It complements Excel by improving reporting and decision support.

---

# Decision 9

## Why separate data into multiple tables?

Manufacturing systems naturally contain multiple entities such as production records, downtime events, products and production lines.

Using separate tables improves data organization and allows proper relational modelling.

---

# Decision 10

## Why calculate OEE?

Overall Equipment Effectiveness combines Availability, Performance and Quality into a single metric.

It is one of the most widely used manufacturing performance indicators.

It allows management to identify operational losses and prioritize improvement efforts.

---

# Decision 11

## Why include business recommendations?

The purpose of manufacturing analytics is not only to visualize production data but also to support operational decision-making.

The project therefore concludes with improvement recommendations based on analytical findings.

---

# Decision 12

## Why create an OEE Improvement Simulator?

Management often needs to evaluate the impact of potential process improvements before implementation.

The simulator estimates how changes in downtime or quality could influence production performance and OEE.