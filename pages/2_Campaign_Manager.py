
import streamlit as st
import sys
from pathlib import Path
import pandas as pd

# Access project modules
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.database import (
    initialize_database,
    get_campaigns,
    create_campaign,
    update_campaign,
    update_campaign_performance,
    delete_campaign
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Campaign Manager | CampusVerse",
    page_icon="📢",
    layout="wide"
)

initialize_database()

st.title("📢 Campaign Manager")
st.caption("Plan, create and monitor attendee acquisition campaigns.")

st.divider()

# --------------------------------------------------
# CAMPAIGN CREATION FORM
# --------------------------------------------------

st.subheader("Create a New Campaign")


   

st.divider()

# --------------------------------------------------
# SAVED CAMPAIGNS
# --------------------------------------------------

st.subheader("Saved Campaigns")

campaigns = get_campaigns()

if campaigns:

    columns = [
        "ID",
        "Campaign Name",
        "Channel",
        "Budget (₹)",
        "Target Attendees",
        "Start Date",
        "End Date",
        "Status",
        "Notes",
        "Created At",
        "Registrations",
        "Verified Attendees"
    ]



    campaign_df = pd.DataFrame(
        campaigns,
        columns=columns
    )

    st.dataframe(
        campaign_df,
        use_container_width=True,
        hide_index=True
    )


    # Calculate campaign performance
    campaign_df["Attendance Conversion (%)"] = (
        campaign_df["Verified Attendees"]
        .div(campaign_df["Registrations"].replace(0, float("nan")))
        * 100
    ).fillna(0).round(2)

    campaign_df["Cost per Verified Attendee (₹)"] = (
        campaign_df["Budget (₹)"]
        .div(campaign_df["Verified Attendees"].replace(0, float("nan")))
    ).fillna(0).round(2)

    st.subheader("Campaign Performance")

    st.dataframe(
        campaign_df[
            [
                "Campaign Name",
                "Registrations",
                "Verified Attendees",
                "Attendance Conversion (%)",
                "Cost per Verified Attendee (₹)"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    # Campaign summary
    total_campaigns = len(campaigns)
    total_budget = campaign_df["Budget (₹)"].sum()
    total_target = campaign_df["Target Attendees"].sum()

    st.divider()
    st.subheader("Campaign Portfolio Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Campaigns", total_campaigns)
    col2.metric("Total Allocated Budget", f"₹{total_budget:,.0f}")
    col3.metric("Combined Attendee Target", f"{total_target:,}")

    
    total_verified_attendees = campaign_df["Verified Attendees"].sum()

    average_cost_per_attendee = (
        total_budget / total_verified_attendees
        if total_verified_attendees > 0
        else 0
    )

    col4, col5 = st.columns(2)

    col4.metric(
        "Total Verified Attendees",
        f"{total_verified_attendees:,}"
    )

    col5.metric(
        "Average Allocated Cost per Attendee",
        f"₹{average_cost_per_attendee:,.2f}"
    )

    st.divider()
    st.subheader("🏆 Best Performing Campaign")

    eligible_campaigns = campaign_df[
        campaign_df["Verified Attendees"] > 0
    ].copy()

    if not eligible_campaigns.empty:

        best_campaign_index = (
            eligible_campaigns[
                "Cost per Verified Attendee (₹)"
            ].idxmin()
        )

        best_campaign = eligible_campaigns.loc[
            best_campaign_index
        ]

        st.success(
            f"Most cost-efficient campaign: "
            f"{best_campaign['Campaign Name']}"
        )

        insight_col1, insight_col2 = st.columns(2)

        insight_col1.metric(
            "Cost per Verified Attendee",
            f"₹{best_campaign['Cost per Verified Attendee (₹)']:,.2f}"
        )

        insight_col2.metric(
            "Attendance Conversion",
            f"{best_campaign['Attendance Conversion (%)']:.1f}%"
        )

    else:
        st.info(
            "No campaign has verified attendees yet. "
            "Update campaign performance to generate insights."
        )



  

else:

    st.info(
        "No campaigns created yet. Use the form above to create your first campaign."
    )

# --------------------------------------------------
# EDIT EXISTING CAMPAIGNS
# --------------------------------------------------

st.divider()

st.subheader("Edit Existing Campaign")

campaigns = get_campaigns()

if campaigns:

    campaign_options = {
        f"{row[1]} (ID: {row[0]})": row
        for row in campaigns
    }

    selected_name = st.selectbox(
        "Select a campaign to edit",
        list(campaign_options.keys())
    )

    selected_campaign = campaign_options[selected_name]

    campaign_id = selected_campaign[0]

    with st.form("edit_campaign_form"):

        st.write(f"Editing: **{selected_campaign[1]}**")

        col1, col2 = st.columns(2)

        with col1:
            updated_budget = st.number_input(
                "Updated Budget (₹)",
                min_value=0.0,
                value=float(selected_campaign[3]),
                step=1000.0
            )

            updated_target = st.number_input(
                "Updated Attendee Target",
                min_value=1,
                value=int(selected_campaign[4]),
                step=10
            )

        with col2:
            updated_status = st.selectbox(
                "Campaign Status",
                ["Planned", "Active", "Paused", "Completed"],
                index=[
                    "Planned",
                    "Active",
                    "Paused",
                    "Completed"
                ].index(selected_campaign[7])
            )

        updated_notes = st.text_area(
            "Updated Notes",
            value=selected_campaign[8] or ""
        )

        update_submitted = st.form_submit_button(
            "Save Changes",
            type="primary"
        )

        if update_submitted:

            update_campaign(
                campaign_id,
                updated_budget,
                updated_target,
                updated_status,
                updated_notes
            )

            st.success("Campaign updated successfully!")

            st.rerun()

else:
    st.info("Create a campaign before trying to edit one.")

st.divider()

st.header("📊 Update Campaign Performance")

campaigns = get_campaigns()

if campaigns:
    campaign_options = {
        f"{row[1]} (ID: {row[0]})": row
        for row in campaigns
    }

    selected_campaign_name = st.selectbox(
        "Select a campaign",
        list(campaign_options.keys())
    )

    selected_campaign = campaign_options[selected_campaign_name]

    campaign_id = selected_campaign[0]
    current_registrations = selected_campaign[10]
    current_attendees = selected_campaign[11]

    
    with st.form("performance_form"):
        registrations = st.number_input(
            "Actual registrations",
            min_value=0,
            value=int(current_registrations),
            step=1
        )

        verified_attendees = st.number_input(
            "Verified attendees",
            min_value=0,
            value=int(current_attendees),
            step=1
        )

        submitted = st.form_submit_button(
            "Save Performance"
        )

        if submitted:
            if verified_attendees > registrations:
                st.error(
                    "Verified attendees cannot exceed actual registrations."
                )
            else:
                update_campaign_performance(
                    campaign_id,
                    int(registrations),
                    int(verified_attendees)
                )

                st.success("Campaign performance updated!")
                st.rerun()


else:
    st.info("Create a campaign first to record its performance.")

st.divider()

st.subheader("🗑️ Delete Campaign")

all_campaigns = get_campaigns()

if all_campaigns:
    delete_options = {
        f"{row[1]} (ID: {row[0]})": row[0]
        for row in all_campaigns
    }

    selected_delete_name = st.selectbox(
        "Select campaign to delete",
        list(delete_options.keys()),
        key="delete_campaign_select"
    )

    selected_delete_id = delete_options[selected_delete_name]

    confirm_delete = st.checkbox(
        "I understand that this action cannot be undone.",
        key="confirm_delete"
    )

    if st.button(
        "Delete Campaign",
        disabled=not confirm_delete
    ):
        delete_campaign(selected_delete_id)
        st.success("Campaign deleted successfully!")
        st.rerun()

else:
    st.info("There are no campaigns available to delete.")
