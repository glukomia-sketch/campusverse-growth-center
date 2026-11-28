
import streamlit as st
from datetime import date
from src.database import (
    initialize_database,
    create_task,
    get_tasks,
    update_task
)

st.set_page_config(
    page_title="Execution Tracker",
    page_icon="📋",
    layout="wide"
)

initialize_database()

st.title("📋 Execution Tracker")
st.markdown("Create, assign and monitor festival execution tasks.")

st.divider()

st.subheader("Create a New Task")

with st.form("create_task_form"):
    task_name = st.text_input("Task Name")
    description = st.text_area("Task Description")
    assigned_to = st.text_input("Assigned To")

    col1, col2, col3 = st.columns(3)

    with col1:
        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"]
        )

    with col2:
        status = st.selectbox(
            "Status",
            ["Not Started", "In Progress", "Completed"]
        )

    with col3:
        due_date = st.date_input(
            "Due Date",
            value=date.today()
        )

    submitted = st.form_submit_button("Create Task")

    if submitted:
        if task_name.strip() and assigned_to.strip():
            create_task(
                task_name,
                description,
                assigned_to,
                priority,
                status,
                due_date.isoformat()
            )
            st.success("Task created successfully!")
            st.rerun()
        else:
            st.error("Please enter both Task Name and Assigned To.")



st.divider()

st.subheader("Festival Task Board")

tasks = get_tasks()
if tasks:
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task[5] == "Completed")
    in_progress_tasks = sum(1 for task in tasks if task[5] == "In Progress")
    pending_tasks = sum(
    1 for task in tasks
    if task[5] in ["Pending", "Not Started"]
)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tasks", total_tasks)
    col2.metric("Completed", completed_tasks)
    col3.metric("In Progress", in_progress_tasks)
    col4.metric("Not Started", pending_tasks)
if tasks:
    task_data = []

    for task in tasks:
        task_data.append({
            "ID": task[0],
            "Task Name": task[1],
            "Description": task[2],
            "Assigned To": task[3],
            "Priority": task[4],
            "Status": task[5],
            "Due Date": task[6]
        })

    st.dataframe(
        task_data,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No tasks have been created yet.")
st.divider()

st.subheader("Update Task Progress")

tasks = get_tasks()

if tasks:
    task_options = {
        f"{task[1]} (ID: {task[0]})": task
        for task in tasks
    }

    selected_label = st.selectbox(
        "Select a task to update",
        list(task_options.keys())
    )

    selected_task = task_options[selected_label]

    with st.form("update_task_form"):

        assigned_to = st.text_input(
            "Assigned To",
            value=selected_task[3]
        )

        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"],
            index=["High", "Medium", "Low"].index(selected_task[4])
        )

        status_options = ["Pending", "Not Started", "In Progress", "Completed"]

        status_options = ["Pending", "Not Started", "In Progress", "Completed"]

        status = st.selectbox(
            "Status",
            status_options,
            index=status_options.index(selected_task[5])
        )

        due_date = st.date_input(
            "Due Date",
            value=(
                date.fromisoformat(selected_task[6])
                if selected_task[6]
                else date.today()
            )
        )

        update_button = st.form_submit_button("Save Changes")

        if update_button:
            update_task(
                selected_task[0],
                assigned_to,
                priority,
                status,
                due_date.isoformat()
            )

            st.success("Task updated successfully!")
            st.rerun()