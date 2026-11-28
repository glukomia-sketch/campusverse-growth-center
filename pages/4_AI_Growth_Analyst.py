
import streamlit as st
from dotenv import load_dotenv
from google import genai
import os
import json
import time
import re

from src.metrics import calculate_metrics

from src.database import (
    initialize_database,
    get_campaigns,
    get_tasks,
    create_task,
    save_chat_message,
    get_chat_history
)
load_dotenv()
def extract_recommendations(answer):
    recommendations = re.findall(
        r"\[TASK\](.*?)\[/TASK\]",
        answer,
        re.DOTALL
    )

    parsed_tasks = []

    fields = {
        "task_name": r"Task Name:",
        "description": r"Description:",
        "assigned_to": r"Assigned To:",
        "priority": r"Priority:",
        "due_date": r"Due Date:"
    }

    for recommendation in recommendations:
        task = {}

        for field, label in fields.items():
            match = re.search(
                label + r"\s*(.*?)(?=\s+(?:Task Name|Description|Assigned To|Priority|Due Date):|$)",
                recommendation,
                re.DOTALL | re.IGNORECASE
            )

            if match:
                task[field] = match.group(1).strip()

        if all(field in task for field in fields):
            parsed_tasks.append(task)

    return parsed_tasks

st.title("🤖 AI Growth Analyst")

answer = None

if "pending_task_proposals" not in st.session_state:
    st.session_state.pending_task_proposals = []

st.markdown(
    "Ask questions about CampusVerse's growth performance."
)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)
# Initialize database and retrieve current records
initialize_database()

# Load historical growth metrics
metrics = calculate_metrics()

# Load campaign and execution records
campaigns = get_campaigns()
tasks = get_tasks()
# Prepare live business data for the AI Analyst

business_context = {
    "historical_metrics": metrics,
    "historical_campaign_performance": [
        {
            "channel": "Campus Ambassadors",
            "spend": 42000,
            "registrations": 520,
            "verified_attendees": 390,
            "attendance_conversion": 75.00,
            "cost_per_verified_attendee": 107.69
        },
        {
            "channel": "Paid Social",
            "spend": 93000,
            "registrations": 680,
            "verified_attendees": 340,
            "attendance_conversion": 50.00,
            "cost_per_verified_attendee": 273.53
        },
        {
            "channel": "Creator Partners",
            "spend": 59000,
            "registrations": 350,
            "verified_attendees": 175,
            "attendance_conversion": 50.00,
            "cost_per_verified_attendee": 337.14
        },
        {
            "channel": "College Partnerships",
            "spend": 31000,
            "registrations": 450,
            "verified_attendees": 385,
            "attendance_conversion": 85.56,
            "cost_per_verified_attendee": 80.52
        },
        {
            "channel": "Student Referrals",
            "spend": 19000,
            "registrations": 350,
            "verified_attendees": 275,
            "attendance_conversion": 78.57,
            "cost_per_verified_attendee": 69.09
        },
        {
            "channel": "Organic Search",
            "spend": 14000,
            "registrations": 250,
            "verified_attendees": 195,
            "attendance_conversion": 78.00,
            "cost_per_verified_attendee": 71.79
        },
        {
            "channel": "Community Groups",
            "spend": 16000,
            "registrations": 200,
            "verified_attendees": 165,
            "attendance_conversion": 82.50,
            "cost_per_verified_attendee": 96.97
        }
    ],
    "campaigns": [
        {
            "id": row[0],
            "campaign_name": row[1],
            "channel": row[2],
            "budget": row[3],
            "target_attendees": row[4],
            "status": row[7],
            "registrations": row[10],
            "verified_attendees": row[11]
        }
        for row in campaigns
    ],

    "tasks": [
        {
            "id": row[0],
            "task_name": row[1],
            "description": row[2],
            "assigned_to": row[3],
            "priority": row[4],
            "status": row[5],
            "due_date": row[6]
        }
        for row in tasks
    ],

    "planning_assumptions": {
        "base_attendance_target": 2500,
        "stretch_attendance_target": 3200,
        "venue_capacity": 3500,
        "festival_duration_days": 2
    }
}

business_context_text = json.dumps(
    business_context,
    indent=2,
    default=str
)


# Confirm that data has loaded
st.success("CampusVerse business data loaded successfully.")

st.write("Historical growth metrics:", metrics)
st.write("Campaign records loaded:", len(campaigns))
st.write("Execution tasks loaded:", len(tasks))
if "messages" not in st.session_state:
    chat_history = get_chat_history()

    st.session_state.messages = [
        {
            "role": role,
            "content": content
        }
        for role, content in chat_history
    ]

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_question = st.chat_input(
    "Ask about attendance, campaigns or growth..."
)

if user_question:
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })
    save_chat_message("user", user_question)
    with st.chat_message("user"):
        st.markdown(user_question)

    conversation = f"""
You are the AI Growth Analyst for CampusVerse,
a fictional inter-college cultural festival in Hyderabad.

YOUR RESPONSIBILITIES:
1. Analyse attendance, registration and campaign performance.
2. Identify growth opportunities and performance problems.
3. Recommend practical, measurable actions.
4. Help the festival team make data-driven decisions.
5. Answer follow-up questions using the available business data.

IMPORTANT DATA RULES:
- Use the business data provided below as your primary source.
- Never invent metrics, campaign results or task updates.
- If information is unavailable, clearly say so.
- Distinguish historical case data from future planning assumptions.
- The historical dataset represents CampusFest 2025 case data.
- Campaign and task records are user-entered demonstration records.
- Do not present demonstration records as actual 2027 performance.
- Historical campaign attribution does not prove causal impact.
- Explain calculations when providing numerical recommendations.

PLANNING ASSUMPTIONS:
- Base attendance target: 2,500 unique verified attendees.
- Stretch attendance target: 3,200.
- Assumed venue capacity: 3,500 unique attendees across two days.
EVIDENCE AND RECOMMENDATION RULES:

1. OBSERVATION: State only what the available data directly proves.
2. HYPOTHESIS: Clearly label possible explanations that are not proven by the data.
3. VALIDATION: Suggest a practical experiment or analysis to test each important hypothesis.
4. Never present correlation or channel attribution as proof of causation.
5. Before recommending that a channel be scaled, consider whether its performance has been validated through a pilot.
6. For every recommendation, explain the supporting evidence, uncertainty, and success metric.
TASK GENERATION RULES:

When you identify an actionable growth recommendation, provide a separate task proposal using exactly this format:

[TASK]
Task Name: Launch Student Referral Pilot
Description: Run a controlled pilot to measure incremental verified attendees generated through student referrals.
Assigned To: Growth Team
Priority: High
Due Date: 2027-01-15
[/TASK]

Rules:
1. Generate a maximum of 3 task proposals per response.
2. Only generate tasks when they are genuinely actionable.
3. Every task must have a clear action and measurable outcome.
4. Use High, Medium, or Low for priority.
5. Use YYYY-MM-DD for the due date.
6. Do not invent confirmed owners or deadlines. If unknown, use "Unassigned" for owner and "Not set" for due date.
7. Task proposals are suggestions only and must never be described as already created.

BUSINESS DATA:
{business_context_text}

CONVERSATION:
"""

    for message in st.session_state.messages:
        conversation += (
            f"\n{message['role'].upper()}: "
            f"{message['content']}"
        )

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Analysing your question..."):

            max_retries = 3
            answer = None

            for attempt in range(max_retries):
                try:
                    response = client.models.generate_content(
                        model="gemini-4-hydrogen",
                        contents=conversation
                    )

                    answer = response.text
                    break

                except Exception as e:
                    error_message = str(e)

                    if "503" in error_message or "UNAVAILABLE" in error_message:
                        if attempt < max_retries - 1:
                            st.warning(
                                f"Gemini is temporarily busy. "
                                f"Retrying ({attempt + 1}/{max_retries - 1})..."
                            )
                            time.sleep(3)
                        else:
                            st.error(
                                "Gemini is still unavailable after 3 attempts. "
                                "Please try again later."
                            )
                    else:
                        st.error(f"AI Analyst error: {e}")
                        break

            
if answer:
    st.markdown(answer)

    recommendations = extract_recommendations(answer)
    st.session_state.pending_task_proposals = recommendations

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
    save_chat_message("assistant", answer)

# Display saved task proposals independently of the AI response
if st.session_state.pending_task_proposals:
    st.subheader("AI-Generated Task Proposals")

    for index, task in enumerate(st.session_state.pending_task_proposals):
        with st.container(border=True):
            st.write(f"**{task['task_name']}**")
            st.write(task["description"])
            st.write(f"Owner: {task['assigned_to']}")
            st.write(f"Priority: {task['priority']}")
            st.write(f"Due Date: {task['due_date']}")

            if st.button(
                "Approve and Create Task",
                key=f"approve_task_{index}"
            ):
                task_created = create_task(
                    task["task_name"],
                    task["description"],
                    task["assigned_to"],
                    task["priority"],
                    "Pending",
                    None if task["due_date"].lower() == "not set"
                    else task["due_date"]
                )

                if task_created:
                    st.success(
                        "Task successfully added to Execution Tracker!"
                    )
                else:
                    st.warning(
                        "This task already exists in the Execution Tracker."
                    )

                st.session_state.pending_task_proposals.pop(index)
                st.rerun()
