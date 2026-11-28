
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. PROJECT AND DATASET SETTINGS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "raw" / "Attendee Dataset.xlsx"

TIMEZONE = "Asia/Kolkata"
REPORT_DATE = "2025-04-20"


# --------------------------------------------------
# 2. HELPER FUNCTIONS
# --------------------------------------------------

def load_sheet(sheet_name):
    """Read a sheet and remove duplicate source IDs."""
    df = pd.read_excel(DATA_FILE, sheet_name=sheet_name)

    id_columns = {
        "People": "person_id",
        "Registrations": "registration_id",
        "Registration History": "history_id",
        "Check-ins": "event_id",
        "Daily Marketing": "activity_id",
    }

    id_column = id_columns.get(sheet_name)

    if id_column:
        df = df.drop_duplicates(subset=[id_column])

    return df


def before_report_date(series):
    """Keep records up to the end of the selected date in IST."""
    dates = pd.to_datetime(series, utc=True, errors="coerce")
    cutoff = (
        pd.Timestamp(REPORT_DATE)
        .tz_localize(TIMEZONE)
        .tz_convert("UTC")
    )
    return dates <= cutoff


# --------------------------------------------------
# 3. CALCULATE GROWTH METRICS
# --------------------------------------------------

def calculate_metrics():

    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    # Load the required sheets
    people = load_sheet("People")
    registrations = load_sheet("Registrations")
    history = load_sheet("Registration History")
    checkins = load_sheet("Check-ins")
    marketing = load_sheet("Daily Marketing")
    targets = pd.read_excel(DATA_FILE, sheet_name="Targets")

    # Only external people count towards attendee growth
    external_people = people[
        (people["person_type"] == "external")
        & before_report_date(people["first_seen_at"])
    ]

    identified_people = external_people["person_id"].nunique()

    external_ids = set(external_people["person_id"].dropna())

    # Count distinct external people with registrations
    registrations = registrations[
        before_report_date(registrations["registered_at"])
        & registrations["person_id"].isin(external_ids)
    ]

    registration_count = registrations["person_id"].nunique()

    # Find the latest eligible registration status
    history = history[
        before_report_date(history["effective_at"])
    ]

    history = history.sort_values("effective_at")

    latest_status = history.drop_duplicates(
        subset=["registration_id"],
        keep="last"
    )

    # Count registration statuses
    status_counts = latest_status["status"].value_counts()

    confirmed = int(status_counts.get("confirmed", 0))
    cancelled = int(status_counts.get("cancelled", 0))
    waitlisted = int(status_counts.get("waitlisted", 0))
    interested = int(status_counts.get("interested", 0))

    # Keep external registrations only
    external_registration_ids = set(registrations["registration_id"])

    external_status = latest_status[
        latest_status["registration_id"].isin(
            external_registration_ids
        )
    ]

    external_status_counts = external_status["status"].value_counts()

    # Verified physical attendance
    checkins = checkins[
        before_report_date(checkins["occurred_at"])
        & (checkins["result"].str.lower() == "admitted")
        & (checkins["verification"].str.lower() == "verified")
        & (checkins["person_id"].isin(external_ids))
    ]

    verified_attendees = checkins["person_id"].nunique()

    # Registered attendees who actually checked in
    registered_attendee_ids = set(
        registrations["person_id"]
    )

    registered_attendees = checkins[
        checkins["person_id"].isin(registered_attendee_ids)
    ]["person_id"].nunique()

    walk_ins = verified_attendees - registered_attendees

    # Marketing spend: include debits and credits
    marketing = marketing[
        before_report_date(marketing["activity_date"])
    ]

    total_spend = marketing["marketing_spend_inr"].sum()

    # Select the target plan active on the reporting date
    targets["effective_at"] = pd.to_datetime(
        targets["effective_at"]
    )

    eligible_targets = targets[
        targets["effective_at"] <= pd.Timestamp(REPORT_DATE)
    ]

    active_target = eligible_targets.sort_values(
        "effective_at"
    ).iloc[-1]

    registration_goal = int(active_target["registration_goal"])
    attendance_goal = int(
        active_target["unique_external_visitors_goal"]
    )
    people_goal = int(
        active_target["identified_external_people_goal"]
    )
    marketing_budget = int(
        active_target["marketing_budget_inr"]
    )

    # Calculate conversion rates
    prospect_conversion = (
        registration_count / identified_people * 100
        if identified_people else 0
    )

    show_up_rate = (
        registered_attendees / registration_count * 100
        if registration_count else 0
    )

    attendance_conversion = (
        verified_attendees / identified_people * 100
        if identified_people else 0
    )

    return {
        "report_date": REPORT_DATE,
        "identified_people": identified_people,
        "people_goal": people_goal,
        "registrations": registration_count,
        "registration_goal": registration_goal,
        "confirmed": int(external_status_counts.get("confirmed", 0)),
        "cancelled": int(external_status_counts.get("cancelled", 0)),
        "waitlisted": int(external_status_counts.get("waitlisted", 0)),
        "interested": int(external_status_counts.get("interested", 0)),
        "registered_attendees": registered_attendees,
        "walk_ins": walk_ins,
        "verified_attendees": verified_attendees,
        "attendance_goal": attendance_goal,
        "marketing_spend": float(total_spend),
        "marketing_budget": marketing_budget,
        "prospect_conversion": prospect_conversion,
        "show_up_rate": show_up_rate,
        "attendance_conversion": attendance_conversion,
    }


# --------------------------------------------------
# 4. DISPLAY THE RESULTS
# --------------------------------------------------

if __name__ == "__main__":

    metrics = calculate_metrics()

    print("\nCAMPUSVERSE GROWTH METRICS")
    print("=" * 45)

    for metric, value in metrics.items():
        if isinstance(value, (int, float)):
            print(f"{metric}: {value:,.2f}")
        else:
            print(f"{metric}: {value}")
