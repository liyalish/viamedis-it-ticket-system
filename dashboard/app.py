import os
from pathlib import Path

import pandas as pd
import psycopg
import streamlit as st
import plotly.express as px
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def get_connection():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

@st.cache_data
def load_tickets():
    query = """
    SELECT 
        t.ticket_id,
        t.title,
        t.description,
        t.status,
        t.priority,
        d.department_name,
        s.system_name,
        e.full_name AS created_by,
        COALESCE(i.full_name, 'Unassigned') AS assigned_to,
        t.created_at,
        t.updated_at,
        t.resolved_at
    FROM tickets t
    JOIN departments d ON t.department_id = d.department_id
    JOIN systems s ON t.system_id = s.system_id
    JOIN employees e ON t.employee_id = e.employee_id
    LEFT JOIN it_staff i ON t.assigned_to = i.it_staff_id
    ORDER BY t.created_at DESC;
    """

    with get_connection() as conn:
        return pd.read_sql(query, conn)


@st.cache_data
def load_reference_data():
    with get_connection() as conn:
        departments = pd.read_sql(
            """
            SELECT 
                department_id, 
                department_name 
            FROM departments 
            ORDER BY department_name;
            """,
            conn
        )

        employees = pd.read_sql(
            """
            SELECT 
                employee_id,
                full_name,
                position,
                department_id
            FROM employees
            ORDER BY full_name;
            """,
            conn
        )

        systems = pd.read_sql(
            """
            SELECT 
                system_id, 
                system_name 
            FROM systems 
            ORDER BY system_name;
            """,
            conn
        )

        it_staff = pd.read_sql(
            """
            SELECT 
                it_staff_id, 
                full_name 
            FROM it_staff 
            ORDER BY full_name;
            """,
            conn
        )

    return departments, employees, systems, it_staff


@st.cache_data
def load_comments():
    query = """
    SELECT
        c.comment_id,
        c.ticket_id,
        t.title,
        c.author_name,
        c.comment_text,
        c.created_at
    FROM ticket_comments c
    JOIN tickets t ON c.ticket_id = t.ticket_id
    ORDER BY c.created_at DESC;
    """

    with get_connection() as conn:
        return pd.read_sql(query, conn)


@st.cache_data
def load_history():
    query = """
    SELECT
        h.history_id,
        h.ticket_id,
        t.title,
        h.old_status,
        h.new_status,
        h.changed_by,
        h.changed_at
    FROM ticket_history h
    JOIN tickets t ON h.ticket_id = t.ticket_id
    ORDER BY h.changed_at DESC;
    """

    with get_connection() as conn:
        return pd.read_sql(query, conn)

def create_ticket(title, description, priority, employee_id, department_id, system_id, assigned_to):
    insert_ticket_query = """
    INSERT INTO tickets (
        title,
        description,
        status,
        priority,
        employee_id,
        department_id,
        system_id,
        assigned_to,
        created_at,
        updated_at
    )
    VALUES (%s, %s, 'Open', %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
    RETURNING ticket_id;
    """

    insert_history_query = """
    INSERT INTO ticket_history (
        ticket_id,
        old_status,
        new_status,
        changed_by,
        changed_at
    )
    VALUES (%s, NULL, 'Open', %s, CURRENT_TIMESTAMP);
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                insert_ticket_query,
                (
                    title,
                    description,
                    priority,
                    employee_id,
                    department_id,
                    system_id,
                    assigned_to
                )
            )

            new_ticket_id = cur.fetchone()[0]

            cur.execute(
                insert_history_query,
                (
                    new_ticket_id,
                    "System"
                )
            )

            conn.commit()

    return new_ticket_id


def update_ticket(ticket_id, new_status, assigned_to, comment_text, changed_by):
    get_old_status_query = """
    SELECT status
    FROM tickets
    WHERE ticket_id = %s;
    """

    update_ticket_query = """
    UPDATE tickets
    SET 
        status = %s,
        assigned_to = %s,
        updated_at = CURRENT_TIMESTAMP,
        resolved_at = CASE 
            WHEN %s IN ('Resolved', 'Closed') THEN CURRENT_TIMESTAMP
            ELSE NULL
        END
    WHERE ticket_id = %s;
    """

    insert_comment_query = """
    INSERT INTO ticket_comments (
        ticket_id,
        author_name,
        comment_text,
        created_at
    )
    VALUES (%s, %s, %s, CURRENT_TIMESTAMP);
    """

    insert_history_query = """
    INSERT INTO ticket_history (
        ticket_id,
        old_status,
        new_status,
        changed_by,
        changed_at
    )
    VALUES (%s, %s, %s, %s, CURRENT_TIMESTAMP);
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(get_old_status_query, (ticket_id,))
            old_status = cur.fetchone()[0]

            cur.execute(
                update_ticket_query,
                (
                    new_status,
                    assigned_to,
                    new_status,
                    ticket_id
                )
            )

            if comment_text.strip():
                cur.execute(
                    insert_comment_query,
                    (
                        ticket_id,
                        changed_by,
                        comment_text.strip()
                    )
                )

            if old_status != new_status:
                cur.execute(
                    insert_history_query,
                    (
                        ticket_id,
                        old_status,
                        new_status,
                        changed_by
                    )
                )

            conn.commit()

st.set_page_config(
    page_title="Viamedis IT Support Dashboard",
    page_icon="🛠️",
    layout="wide"
)

st.title("Internal IT Support Ticket Dashboard")
st.caption("Prototype for Viamedis Kosshy Medical Center")


if "success_message" in st.session_state:
    st.success(st.session_state["success_message"])
    del st.session_state["success_message"]


try:
    df = load_tickets()
    comments_df = load_comments()
    history_df = load_history()
    departments_df, employees_df, systems_df, it_staff_df = load_reference_data()

except Exception as error:
    st.error("Database connection error. Please check PostgreSQL and .env settings.")
    st.exception(error)
    st.stop()


df["created_at"] = pd.to_datetime(df["created_at"])
df["updated_at"] = pd.to_datetime(df["updated_at"])
df["resolved_at"] = pd.to_datetime(df["resolved_at"])

if not comments_df.empty:
    comments_df["created_at"] = pd.to_datetime(comments_df["created_at"])

if not history_df.empty:
    history_df["changed_at"] = pd.to_datetime(history_df["changed_at"])

total_tickets = len(df)
open_tickets = len(df[df["status"] == "Open"])
in_progress_tickets = len(df[df["status"] == "In Progress"])
critical_tickets = len(df[df["priority"] == "Critical"])

resolved_df = df[df["resolved_at"].notna()].copy()

if not resolved_df.empty:
    resolved_df["resolution_hours"] = (
        resolved_df["resolved_at"] - resolved_df["created_at"]
    ).dt.total_seconds() / 3600

    avg_resolution = round(resolved_df["resolution_hours"].mean(), 2)
else:
    avg_resolution = 0


col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Tickets", total_tickets)
col2.metric("Open", open_tickets)
col3.metric("In Progress", in_progress_tickets)
col4.metric("Critical", critical_tickets)
col5.metric("Avg Resolution Hours", avg_resolution)

st.divider()

st.subheader("Create New IT Ticket")

with st.expander("Open ticket creation form"):
    with st.form("create_ticket_form"):
        new_title = st.text_input("Ticket title")

        new_description = st.text_area("Problem description")

        new_priority = st.selectbox(
            "Priority",
            options=["Low", "Medium", "High", "Critical"],
            index=1
        )

        employee_options = {
            f"{row.full_name} — {row.position}": row.employee_id
            for row in employees_df.itertuples()
        }

        selected_employee_label = st.selectbox(
            "Employee who created the ticket",
            options=list(employee_options.keys())
        )

        selected_employee_id = employee_options[selected_employee_label]

        selected_employee_row = employees_df[
            employees_df["employee_id"] == selected_employee_id
        ].iloc[0]

        selected_department_id = int(selected_employee_row["department_id"])

        department_name = departments_df[
            departments_df["department_id"] == selected_department_id
        ]["department_name"].iloc[0]

        st.info(f"Department: {department_name}")

        system_options = {
            row.system_name: row.system_id
            for row in systems_df.itertuples()
        }

        selected_system_name = st.selectbox(
            "Related IT system",
            options=list(system_options.keys())
        )

        selected_system_id = system_options[selected_system_name]

        it_staff_options = {"Unassigned": None}

        for row in it_staff_df.itertuples():
            it_staff_options[row.full_name] = row.it_staff_id

        selected_it_staff_name = st.selectbox(
            "Assign to IT specialist",
            options=list(it_staff_options.keys())
        )

        selected_it_staff_id = it_staff_options[selected_it_staff_name]

        submitted = st.form_submit_button("Create Ticket")

        if submitted:
            if not new_title.strip():
                st.error("Please enter the ticket title.")

            elif not new_description.strip():
                st.error("Please enter the problem description.")

            else:
                new_ticket_id = create_ticket(
                    title=new_title.strip(),
                    description=new_description.strip(),
                    priority=new_priority,
                    employee_id=int(selected_employee_id),
                    department_id=int(selected_department_id),
                    system_id=int(selected_system_id),
                    assigned_to=None if selected_it_staff_id is None else int(selected_it_staff_id)
                )

                st.cache_data.clear()
                st.session_state["success_message"] = f"Ticket #{new_ticket_id} created successfully."
                st.rerun()


st.divider()

st.subheader("Update Existing Ticket")

with st.expander("Open ticket update form"):
    active_tickets_df = df[df["status"].isin(["Open", "In Progress", "Resolved"])].copy()

    if active_tickets_df.empty:
        st.info("There are no active tickets to update.")

    else:
        ticket_options = {
            f"#{row.ticket_id} — {row.title} ({row.status})": row.ticket_id
            for row in active_tickets_df.itertuples()
        }

        selected_ticket_label = st.selectbox(
            "Select ticket",
            options=list(ticket_options.keys())
        )

        selected_ticket_id = ticket_options[selected_ticket_label]

        selected_ticket_row = active_tickets_df[
            active_tickets_df["ticket_id"] == selected_ticket_id
        ].iloc[0]

        st.write("Current status:", selected_ticket_row["status"])
        st.write("Current priority:", selected_ticket_row["priority"])
        st.write("Related system:", selected_ticket_row["system_name"])
        st.write("Currently assigned to:", selected_ticket_row["assigned_to"])

        with st.form("update_ticket_form"):
            status_list = ["Open", "In Progress", "Resolved", "Closed"]

            new_status = st.selectbox(
                "New status",
                options=status_list,
                index=status_list.index(selected_ticket_row["status"])
            )

            it_staff_options_update = {"Unassigned": None}

            for row in it_staff_df.itertuples():
                it_staff_options_update[row.full_name] = row.it_staff_id

            current_assigned_to = selected_ticket_row["assigned_to"]

            if current_assigned_to in it_staff_options_update:
                assigned_index = list(it_staff_options_update.keys()).index(current_assigned_to)
            else:
                assigned_index = 0

            selected_it_staff_update = st.selectbox(
                "Assigned IT specialist",
                options=list(it_staff_options_update.keys()),
                index=assigned_index
            )

            selected_it_staff_update_id = it_staff_options_update[selected_it_staff_update]

            update_comment = st.text_area(
                "Comment",
                placeholder="Example: Checked access permissions and started troubleshooting."
            )

            submitted_update = st.form_submit_button("Update Ticket")

            if submitted_update:
                update_ticket(
                    ticket_id=int(selected_ticket_id),
                    new_status=new_status,
                    assigned_to=None if selected_it_staff_update_id is None else int(selected_it_staff_update_id),
                    comment_text=update_comment,
                    changed_by=selected_it_staff_update
                )

                st.cache_data.clear()
                st.session_state["success_message"] = f"Ticket #{selected_ticket_id} updated successfully."
                st.rerun()


st.divider()

st.subheader("Ticket Filters")

filter_col1, filter_col2, filter_col3 = st.columns(3)

status_filter = filter_col1.multiselect(
    "Status",
    options=sorted(df["status"].unique()),
    default=sorted(df["status"].unique())
)

priority_filter = filter_col2.multiselect(
    "Priority",
    options=sorted(df["priority"].unique()),
    default=sorted(df["priority"].unique())
)

system_filter = filter_col3.multiselect(
    "System",
    options=sorted(df["system_name"].unique()),
    default=sorted(df["system_name"].unique())
)

filtered_df = df[
    (df["status"].isin(status_filter)) &
    (df["priority"].isin(priority_filter)) &
    (df["system_name"].isin(system_filter))
]

st.subheader("Ticket List")

st.dataframe(
    filtered_df[
        [
            "ticket_id",
            "title",
            "status",
            "priority",
            "department_name",
            "system_name",
            "created_by",
            "assigned_to",
            "created_at",
            "resolved_at"
        ]
    ],
    use_container_width=True
)

st.divider()

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Tickets by Status")

    status_counts = filtered_df["status"].value_counts().reset_index()
    status_counts.columns = ["status", "total"]

    fig_status = px.bar(
        status_counts,
        x="status",
        y="total",
        text="total"
    )

    st.plotly_chart(fig_status, use_container_width=True)

with chart_col2:
    st.subheader("Tickets by Priority")

    priority_counts = filtered_df["priority"].value_counts().reset_index()
    priority_counts.columns = ["priority", "total"]

    fig_priority = px.pie(
        priority_counts,
        names="priority",
        values="total",
        hole=0.4
    )

    st.plotly_chart(fig_priority, use_container_width=True)


chart_col3, chart_col4 = st.columns(2)

with chart_col3:
    st.subheader("Tickets by System")

    system_counts = filtered_df["system_name"].value_counts().reset_index()
    system_counts.columns = ["system_name", "total"]

    fig_system = px.bar(
        system_counts,
        x="system_name",
        y="total",
        text="total"
    )

    st.plotly_chart(fig_system, use_container_width=True)

with chart_col4:
    st.subheader("Tickets by Department")

    department_counts = filtered_df["department_name"].value_counts().reset_index()
    department_counts.columns = ["department_name", "total"]

    fig_department = px.bar(
        department_counts,
        x="department_name",
        y="total",
        text="total"
    )

    st.plotly_chart(fig_department, use_container_width=True)


st.divider()

st.subheader("Tickets Created Over Time")

tickets_by_day = (
    filtered_df
    .groupby(filtered_df["created_at"].dt.date)
    .size()
    .reset_index(name="total")
)

tickets_by_day.columns = ["date", "total"]

fig_time = px.line(
    tickets_by_day,
    x="date",
    y="total",
    markers=True
)

st.plotly_chart(fig_time, use_container_width=True)


st.divider()

st.subheader("Active Critical or High Priority Tickets")

active_important = filtered_df[
    (filtered_df["status"].isin(["Open", "In Progress"])) &
    (filtered_df["priority"].isin(["High", "Critical"]))
]

st.dataframe(
    active_important[
        [
            "ticket_id",
            "title",
            "status",
            "priority",
            "department_name",
            "system_name",
            "assigned_to",
            "created_at"
        ]
    ],
    use_container_width=True
)


st.divider()

st.subheader("Ticket Comments and Status History")

tab1, tab2 = st.tabs(["Comments", "Status History"])

with tab1:
    if comments_df.empty:
        st.info("No comments available.")
    else:
        st.dataframe(
            comments_df[
                [
                    "comment_id",
                    "ticket_id",
                    "title",
                    "author_name",
                    "comment_text",
                    "created_at"
                ]
            ],
            use_container_width=True
        )

with tab2:
    if history_df.empty:
        st.info("No history records available.")
    else:
        st.dataframe(
            history_df[
                [
                    "history_id",
                    "ticket_id",
                    "title",
                    "old_status",
                    "new_status",
                    "changed_by",
                    "changed_at"
                ]
            ],
            use_container_width=True
        )