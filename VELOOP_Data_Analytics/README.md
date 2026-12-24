# VELOOP Rewards — Product Analytics, Data Readiness & Data Management Blueprint

> **Data Authenticity Notice:** All quantitative profiling, data quality audit counts, and feasibility checks in this repository come strictly from **SIMULATED / FICTIONAL datasets** created for analytical testing only (01 April 2026 – 15 September 2026). None of these figures represent actual VELOOP users, earnings, withdrawals, revenue, retention, conversion rates, or production performance.

---

## Project Overview

**Role:** Data Analyst Intern (Task 01)  
**Author:** Arpan Kalbhut  
**Project Title:** Product Analytics, Data Readiness & Data Management Blueprint  
**Objective:** Build an audit-ready, scalable, and engineering-usable analytics foundation for **VELOOP Rewards** before full production volume exists — defining what to collect, how to structure it, how to validate data quality, what to measure, and what engineering should build first.

### Headline Summary

| Dimension | Metric | Notes |
| :--- | :---: | :--- |
| **Product Scope Mapped** | **15 modules** | User Event vs. System Event vs. Business Outcome |
| **Production Events Specified** | **32 events** | Standardized `object_action` snake_case naming |
| **Enterprise Data Dictionary** | **80 fields** | Across 9 entities with validation & sensitivity tags |
| **Reproducible KPIs Defined** | **35 KPIs** | Zero fictional targets (12 calculable now · 1 partial · 22 need new schemas) |
| **Dashboard Visual Specs** | **28 visuals** | All 7 dashboards specified (Tab 10: Metric, Calc, Filters, Refresh, Decision) |
| **Simulated Clean Rows Profiled** | **65,929 rows** | Behavior workbook (6 clean tables; 0 orphan keys) |
| **DQ Audit Issues Detected** | **10 issues** | 80 affected record instances across messy/audit sheets |
| **Source & Assumption Register** | **15 rows** | 5 confirmed source facts + 10 open assumptions (`Date Checked` & `Notes`) |
| **Implementation Backlog** | **12 items** | Prioritized Pre-launch (`Critical`/`High`) vs. Post-launch (`Medium`) |

---

## Browser-Ready PDF Reports (Click to Preview in GitHub)

* **[01 — Executive Summary & Final Consolidated Report (PDF)](deliverables/pdf/VELOOP_01_Executive_Summary_and_Final_Report.pdf)** · [Editable DOCX](deliverables/VELOOP_01_Executive_Summary_and_Final_Report.docx)
* **[02 — Domain Analytics Specifications: User, Rewards, Wallet/Withdrawals & Referrals (PDF)](deliverables/pdf/VELOOP_02_Domain_Analytics_Specifications.pdf)** · [Editable DOCX](deliverables/VELOOP_02_Domain_Analytics_Specifications.docx)
* **[03 — Developer Analytics Handoff (PDF)](deliverables/pdf/VELOOP_03_Developer_Analytics_Handoff.pdf)** · [Editable DOCX](deliverables/VELOOP_03_Developer_Analytics_Handoff.docx)
* **[04 — Pipeline, Data Quality Controls, Privacy & Change Management (PDF)](deliverables/pdf/VELOOP_04_Governance_Pipeline_and_Change_Mgmt.pdf)** · [Editable DOCX](deliverables/VELOOP_04_Governance_Pipeline_and_Change_Mgmt.docx)
* **Consolidated 11-Tab Excel Workbook:** [`deliverables/VELOOP_Rewards_Analytics_Deliverables_Pack.xlsx`](deliverables/VELOOP_Rewards_Analytics_Deliverables_Pack.xlsx)

---

## Repository Structure

```text
VELOOP_Data_Analytics/
├── README.md
├── .gitignore
├── deliverables/
│   ├── VELOOP_Rewards_Analytics_Deliverables_Pack.xlsx
│   ├── VELOOP_01_Executive_Summary_and_Final_Report.docx
│   ├── VELOOP_02_Domain_Analytics_Specifications.docx
│   ├── VELOOP_03_Developer_Analytics_Handoff.docx
│   ├── VELOOP_04_Governance_Pipeline_and_Change_Mgmt.docx
│   └── pdf/
│       ├── VELOOP_01_Executive_Summary_and_Final_Report.pdf
│       ├── VELOOP_02_Domain_Analytics_Specifications.pdf
│       ├── VELOOP_03_Developer_Analytics_Handoff.pdf
│       └── VELOOP_04_Governance_Pipeline_and_Change_Mgmt.pdf
├── diagrams/
│   ├── er_diagram_logical_data_model.png
│   ├── data_pipeline_architecture.png
│   ├── dashboard_wireframes.png
│   └── simulated_dq_and_kpi_readiness.png
├── scripts/
│   ├── data_profiling_and_dq_audit.py
│   └── requirements.txt
└── data_simulated/
    ├── DATA_AUTHENTICITY_NOTICE.md
    ├── VELoop_Rewards_Data_01_Sanitized.xlsx
    └── VELOOP_Simulated_User_Behavior_1000_Sanitized.xlsx
```

---

## Architecture & Visual Highlights

### 1. Logical Data Model (ER Diagram — 9 Entities)
![VELOOP Logical Data Model ER Diagram](diagrams/er_diagram_logical_data_model.png)

### 2. Practical Data Pipeline & Layered Quality Gates
![VELOOP Data Pipeline Architecture](diagrams/data_pipeline_architecture.png)

### 3. KPI Readiness & Simulated Data Audit Summary
![VELOOP KPI Readiness and DQ Audit Summary](diagrams/simulated_dq_and_kpi_readiness.png)

### 4. Seven-Dashboard Analytics Blueprint (Wireframes)
![VELOOP 7-Dashboard Wireframes](diagrams/dashboard_wireframes.png)

---

## Key Analytical Findings (Simulated Test Data)

### KPI Feasibility Split (35 KPIs)
* **Calculable Now (`Yes` — 12 KPIs):** User (6) and Engagement (6), including DAU, MAU, Stickiness, Onboarding Completion, Feature Adoption, and Task Completion Rate.
* **Partially Calculable (`Partial` — 1 KPI):** Task-level Reward Credit Rate (`reward_status` is present, while `reward_amount` and `reward_unit` are absent).
* **Requires New Schema (`No` — 22 KPIs):** Rewards (4), Wallet (5), Withdrawals (6), Referrals (4), and Support/Content (3) require dedicated backend ledger and funnel tables not included in the supplied workbooks.

### Data Quality Issues Identified (10 Issues / 80 Records)
* **Critical (2 issues, 18 rows):** 8 duplicate `user_id`s in `Users_Messy_Audit`; 10 duplicate `event_id`s in `10_Event_Data_Quality_Audit`.
* **High (2 issues, 2 rows):** 1 malformed timestamp (`2026-14-02 12:00` on `VLUSR000024`); 1 missing `registration_datetime`.
* **Medium (4 issues, 19 rows):** 4 trailing-space/lowercase `'success '` statuses; 5 lowercase `feature_name` entries; 6 unexpected nulls in required user fields; 4 negative `days_since_registration` values (`-0.8` min).
* **Low (2 issues, 41 rows):** 1 null `gender`; 40 null `session_id`s across async milestones in `06_Milestones`.

### Cross-Table Reconciliation Checks
* `04_Daily_Activity` sums to `13,909` tasks / `5,204` completed vs. `9,846` rows / `5,627` completed in `05_Task_Activity`.
* `02_Sessions.events_in_session` averages `10.44` vs. `4.51` raw events/session in `03_Feature_Events`.

---

## Reproducing the Audit Script

```bash
cd scripts
pip install -r requirements.txt
python data_profiling_and_dq_audit.py
```

---

## Governance Rules Applied
1. Never present simulated counts as actual VELOOP company performance.
2. Never invent unverified internal mechanics, thresholds, or fictional KPI targets.
3. Exclude passwords, API keys, authentication secrets, payment credentials, and unnecessary PII.
4. Keep confirmed source facts and open unknowns separated in `08_Assumption_Register` (with `Date Checked` and `Notes`) until verified by Engineering or Product.
