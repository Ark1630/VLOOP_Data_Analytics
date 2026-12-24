"""
VELOOP Rewards — Simulated Data Profiling, Referential Integrity & Data Quality Audit
=====================================================================================
DATA AUTHENTICITY NOTICE:
All datasets read by this script are SIMULATED / FICTIONAL datasets created strictly
for analytical testing. None of the printed outputs represent actual VELOOP users,
earnings, withdrawals, retention, conversion rates, or production metrics.

Usage:
    cd scripts
    pip install -r requirements.txt
    python data_profiling_and_dq_audit.py
"""

from pathlib import Path
import pandas as pd


def resolve_data_dir() -> Path:
    """Locate data_simulated/ whether run from repo root or scripts/."""
    here = Path(__file__).resolve().parent
    candidates = [here.parent / "data_simulated", Path("data_simulated")]
    for c in candidates:
        if c.exists():
            return c
    raise FileNotFoundError("Could not locate 'data_simulated' folder.")


def profile_users_workbook(path: Path) -> None:
    print("\n" + "=" * 72)
    print(f"WORKBOOK 1: {path.name} (SIMULATED DATA)")
    print("=" * 72)
    with pd.ExcelFile(path, engine="openpyxl") as xls:
        u_clean = pd.read_excel(xls, sheet_name="Users_1000_Clean")
        u_messy = pd.read_excel(xls, sheet_name="Users_Messy_Audit")

    print(f"Users_1000_Clean  : {len(u_clean):,} rows x {u_clean.shape[1]} cols | unique user_id = {u_clean['user_id'].nunique():,}")
    print(f"Reg date range    : {u_clean['registration_datetime'].min()} to {u_clean['registration_datetime'].max()}")
    print(f"Account status    : {u_clean['account_status'].value_counts().to_dict()}")
    print(f"Onboarding status : {u_clean['onboarding_status'].value_counts().to_dict()}")
    print(f"Active 7d / 30d   : {int((u_clean['is_active_7d'] == 'Yes').sum())} / {int((u_clean['is_active_30d'] == 'Yes').sum())}")

    neg_days = int((pd.to_numeric(u_clean["days_since_registration"], errors="coerce") < 0).sum())
    print(f"[DQ-006] Clean negative days_since_registration: {neg_days} rows (min={u_clean['days_since_registration'].min()})")

    print("\n--- Users_Messy_Audit Anomalies ---")
    dup_uid = int(u_messy["user_id"].duplicated().sum())
    reg_parsed = pd.to_datetime(u_messy["registration_datetime"], errors="coerce")
    bad_dates = u_messy.loc[reg_parsed.isnull() & u_messy["registration_datetime"].notnull(), ["user_id", "registration_datetime"]]
    miss_reg = int(u_messy["registration_datetime"].isnull().sum())
    print(f"[DQ-001] Duplicate user_id rows      : {dup_uid}")
    print(f"[DQ-002] Malformed reg_datetime rows : {len(bad_dates)} -> {bad_dates.to_dict('records')}")
    print(f"[DQ-003] Missing reg_datetime rows   : {miss_reg}")

    req_cols = ["age", "city", "primary_device", "acquisition_source", "onboarding_status", "email_verification_status"]
    req_null_diff = {c: int(u_messy[c].isnull().sum() - u_clean[c].isnull().sum()) for c in req_cols}
    print(f"[DQ-004] Unexpected required nulls   : {req_null_diff} (sum={sum(req_null_diff.values())})")
    print(f"[DQ-005] Unexpected gender nulls     : {int(u_messy['gender'].isnull().sum() - u_clean['gender'].isnull().sum())}")


def profile_behavior_workbook(path: Path) -> None:
    print("\n" + "=" * 72)
    print(f"WORKBOOK 2: {path.name} (SIMULATED DATA)")
    print("=" * 72)
    with pd.ExcelFile(path, engine="openpyxl") as xls:
        users = pd.read_excel(xls, sheet_name="01_Users_1000")
        sessions = pd.read_excel(xls, sheet_name="02_Sessions")
        events = pd.read_excel(xls, sheet_name="03_Feature_Events")
        daily = pd.read_excel(xls, sheet_name="04_Daily_Activity")
        tasks = pd.read_excel(xls, sheet_name="05_Task_Activity")
        milestones = pd.read_excel(xls, sheet_name="06_Milestones")
        messy_events = pd.read_excel(xls, sheet_name="10_Event_Data_Quality_Audit")

    total_clean = len(users) + len(sessions) + len(events) + len(daily) + len(tasks) + len(milestones)
    print(f"01_Users_1000     : {len(users):,} rows | unique user_id = {users['user_id'].nunique():,}")
    print(f"02_Sessions       : {len(sessions):,} rows | unique session_id = {sessions['session_id'].nunique():,}")
    print(f"03_Feature_Events : {len(events):,} rows | unique event_id = {events['event_id'].nunique():,}")
    print(f"04_Daily_Activity : {len(daily):,} rows | unique active user_id = {daily['user_id'].nunique():,}")
    print(f"05_Task_Activity  : {len(tasks):,} rows | unique activity_id = {tasks['activity_id'].nunique():,}")
    print(f"06_Milestones     : {len(milestones):,} rows | unique user_id = {milestones['user_id'].nunique():,}")
    print(f"TOTAL CLEAN ROWS  : {total_clean:,}")

    # Referential Integrity
    print("\n--- Referential Integrity Checks (Clean Tables) ---")
    u_ids = set(users["user_id"])
    s_ids = set(sessions["session_id"])
    for name, df in [("Sessions", sessions), ("Feature_Events", events), ("Daily_Activity", daily), ("Task_Activity", tasks), ("Milestones", milestones)]:
        orphans = len(set(df["user_id"]) - u_ids)
        print(f"  {name:16s} -> Users orphan user_ids      : {orphans}")
    for name, df in [("Feature_Events", events), ("Task_Activity", tasks), ("Milestones", milestones)]:
        orphans = len(set(df["session_id"].dropna()) - s_ids)
        print(f"  {name:16s} -> Sessions orphan session_ids: {orphans}")

    # Cross-table reconciliation check
    print("\n--- Cross-Table Reconciliation Notes ---")
    print(f"  04_Daily_Activity.task_count sum       = {int(daily['task_count'].sum()):,} vs 05_Task_Activity rows       = {len(tasks):,}")
    print(f"  04_Daily_Activity.completed_task sum   = {int(daily['completed_task_count'].sum()):,} vs 05_Task_Activity Completed = {int((tasks['task_status']=='Completed').sum()):,}")
    print(f"  02_Sessions.events_in_session mean     = {sessions['events_in_session'].mean():.2f} vs raw events/session      = {len(events)/len(sessions):.2f}")

    # Task status & Reward status
    print("\n--- Simulated Task Outcomes (05_Task_Activity) ---")
    print("  Task status   :", tasks["task_status"].value_counts().to_dict())
    print("  Reward status :", tasks["reward_status"].value_counts().to_dict())
    print("  Failure reason:", tasks["failure_reason"].value_counts(dropna=True).to_dict())

    # Messy events audit
    print("\n--- 10_Event_Data_Quality_Audit Anomalies ---")
    dup_evt = int(messy_events["event_id"].duplicated().sum())
    ws_status = int((messy_events["event_status"].dropna().astype(str) != messy_events["event_status"].dropna().astype(str).str.strip()).sum())
    bad_feat = (~messy_events["feature_name"].isin(events["feature_name"].unique()))
    null_ms_sid = int(milestones["session_id"].isnull().sum())
    print(f"[DQ-007] Duplicate event_id rows           : {dup_evt}")
    print(f"[DQ-008] Trailing-space event_status rows  : {ws_status} -> {messy_events.loc[messy_events['event_status'].astype(str).str.strip() != messy_events['event_status'].astype(str), 'event_status'].unique().tolist()}")
    print(f"[DQ-009] Lowercase feature_name rows       : {int(bad_feat.sum())} -> {messy_events.loc[bad_feat, 'feature_name'].value_counts().to_dict()}")
    print(f"[DQ-010] Null session_id in 06_Milestones  : {null_ms_sid}")


def main() -> None:
    data_dir = resolve_data_dir()
    print("SIMULATED DATA — CREATED FOR ANALYTICAL TESTING ONLY.")
    profile_users_workbook(data_dir / "VELoop_Rewards_Data_01_Sanitized.xlsx")
    profile_behavior_workbook(data_dir / "VELOOP_Simulated_User_Behavior_1000_Sanitized.xlsx")
    print("\nAudit complete.")


if __name__ == "__main__":
    main()
