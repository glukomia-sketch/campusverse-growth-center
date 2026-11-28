
import streamlit as st
import plotly.graph_objects as go
import sys
from pathlib import Path

# Make project root accessible
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.metrics import calculate_metrics

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CampusVerse Growth Center",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 CampusVerse Growth Center")
st.caption("Attendee Growth Analytics | Hyderabad | CampusVerse 2027")

st.divider()

# --------------------------------------------------
# LOAD METRICS
# --------------------------------------------------

metrics = calculate_metrics()

attendees = metrics["verified_attendees"]

# CampusVerse 2027 planning targets
attendance_goal = 2500
stretch_target = 3200
venue_capacity = 3500

registrations = metrics["registrations"]
registration_goal = metrics["registration_goal"]

identified_people = metrics["identified_people"]
marketing_spend = metrics["marketing_spend"]
marketing_budget = metrics["marketing_budget"]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.subheader("Growth Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Verified Attendees",
    f"{attendees:,}",
    f"{attendees - attendance_goal:+,} vs historical goal"
)

col2.metric(
    "Registrations",
    f"{registrations:,}",
    f"{registrations - registration_goal:+,} vs goal"
)

col3.metric(
    "Prospects Identified",
    f"{identified_people:,}"
)

budget_utilisation = (
    marketing_spend / marketing_budget * 100
    if marketing_budget else 0
)

col4.metric(
    "Marketing Budget Used",
    f"₹{marketing_spend:,.0f}",
    f"{budget_utilisation:.1f}% utilised"
)

st.divider()

# --------------------------------------------------
# ATTENDANCE TARGET PROGRESS
# --------------------------------------------------

st.subheader("Attendance Target Progress")

progress = min(attendees / attendance_goal, 1.0) if attendance_goal else 0

st.progress(progress)

st.write(
    f"**{attendees:,}** verified attendees against a target of "
    f"**{attendance_goal:,}** "
    f"({attendees / attendance_goal * 100:.1f}% achieved)"
    if attendance_goal else "No attendance target available."
)

st.divider()

# --------------------------------------------------
# REGISTRATION FUNNEL
# --------------------------------------------------

st.subheader("Audience Growth Funnel")

funnel = go.Figure(
    go.Funnel(
        y=[
            "Identified People",
            "Registrations",
            "Registered Attendees"
        ],
        x=[
            identified_people,
            registrations,
            metrics["registered_attendees"]
        ],
        textinfo="value+percent initial"
    )
)

funnel.update_layout(
    height=430,
    margin=dict(l=20, r=20, t=30, b=20)
)

st.plotly_chart(funnel, use_container_width=True)

st.caption(
    "Walk-ins are excluded from the registration funnel "
    "and reported separately."
)

# --------------------------------------------------
# MARKETING BUDGET
# --------------------------------------------------

st.subheader("Marketing Budget Utilisation")

budget_col1, budget_col2 = st.columns(2)

with budget_col1:
    st.metric("Actual Net Spend", f"₹{marketing_spend:,.0f}")
    st.metric("Approved Budget", f"₹{marketing_budget:,.0f}")

with budget_col2:
    remaining = marketing_budget - marketing_spend

    st.metric("Budget Remaining", f"₹{remaining:,.0f}")

    st.progress(min(max(budget_utilisation / 100, 0), 1))

    st.caption(f"{budget_utilisation:.1f}% of the budget utilised")

st.divider()

# --------------------------------------------------
# ATTENDANCE BREAKDOWN
# --------------------------------------------------

st.subheader("Physical Attendance Breakdown")

attendance_col1, attendance_col2 = st.columns(2)

attendance_col1.metric(
    "Registered Attendees",
    f"{metrics['registered_attendees']:,}"
)

attendance_col2.metric(
    "Walk-in Attendees",
    f"{metrics['walk_ins']:,}"
)

st.caption(
    "Attendance represents unique external people with verified, admitted check-ins. "
    "Walk-ins are shown separately."
)

st.divider()

st.caption(
    f"Reporting date: {metrics['report_date']} | "
    "Source: Peer-provided CampusFest 2025 case dataset"
)
st.subheader("CampusVerse 2027 Attendance Targets")

target_col1, target_col2, target_col3 = st.columns(3)

target_col1.metric("Base Target", f"{attendance_goal:,}")
target_col2.metric("Stretch Target", f"{stretch_target:,}")
target_col3.metric("Assumed Venue Capacity", f"{venue_capacity:,}")

st.caption(
    "These are proposed 2027 planning targets, "
    "separate from the 2025 historical dataset goals."
)