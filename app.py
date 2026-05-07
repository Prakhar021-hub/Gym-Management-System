import streamlit as st
from db import init_db, c, conn
from auth import login
from utils import calculate_days_left
from datetime import datetime
import pandas as pd

init_db()

# Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    login()
    st.stop()

st.title("🏋️ Gym Management")

menu = ["Add Member", "View Members", "Backup"]
choice = st.sidebar.selectbox("Menu", menu)

# -------- ADD MEMBER --------
if choice == "Add Member":
    name = st.text_input("Name")
    phone = st.text_input("Phone")
    duration = st.selectbox("Plan (days)", [30, 90, 180, 365])
    amount_paid = st.number_input("Amount Paid", min_value=0, step=100)

    if st.button("Add"):
        start_date = datetime.now().strftime("%Y-%m-%d")
        c.execute(
            "INSERT INTO members (name, phone, start_date, duration, amount_paid) VALUES (?, ?, ?, ?, ?)",
            (name, phone, start_date, duration, amount_paid)
        )
        conn.commit()
        st.success("Member Added")

# -------- VIEW MEMBERS --------
elif choice == "View Members":
    search = st.text_input("Search by name or phone")

    c.execute("SELECT * FROM members")
    data = c.fetchall()

    for m in data:
        # Updated unpack (added amount_paid)
        id, name, phone, start_date, duration, total_pause_days, pause_start, is_paused, fee_paid, amount_paid = m

        # Search filter
        if search and search.lower() not in name.lower() and search not in phone:
            continue

        days_left = calculate_days_left(
            start_date, duration, total_pause_days, is_paused, pause_start
        )

        # Alerts
        if 0 <= days_left <= 5:
            st.warning(f"{name} expiring in {days_left} days")

        if days_left < 0:
            st.error(f"{name} membership expired")
            st.write("⚠️ Needs renewal")

        # Display
        st.write(f"### {name}")
        st.write(f"📞 {phone}")
        st.write(f"⏳ Days Left: {days_left}")
        st.write(f"💰 Fee Paid: {'Yes' if fee_paid else 'No'}")
        st.write(f"💵 Amount Paid: ₹{amount_paid}")
        st.write(f"Status: {'Paused' if is_paused else 'Active'}")

        # -------- ACTION BUTTONS --------
        col1, col2, col3 = st.columns(3)

        # Pause
        if col1.button(f"Pause {id}"):
            if not is_paused:
                today = datetime.now().strftime("%Y-%m-%d")
                c.execute(
                    "UPDATE members SET is_paused=1, pause_start=? WHERE id=?",
                    (today, id)
                )
                conn.commit()

        # Resume
        if col2.button(f"Resume {id}"):
            if is_paused and pause_start:
                paused_days = (
                    datetime.now() - datetime.strptime(pause_start, "%Y-%m-%d")
                ).days

                c.execute(
                    """UPDATE members 
                       SET is_paused=0,
                           total_pause_days = total_pause_days + ?,
                           pause_start=NULL 
                       WHERE id=?""",
                    (paused_days, id)
                )
                conn.commit()

        # Fee toggle
        if col3.button(f"Fee {id}"):
            c.execute(
                "UPDATE members SET fee_paid = NOT fee_paid WHERE id=?",
                (id,)
            )
            conn.commit()

        # -------- RENEW SECTION --------
        st.markdown("#### 🔄 Renew Membership")

        renew_duration = st.selectbox(
            f"Select Plan {id}", [30, 90, 180, 365], key=f"renew_{id}"
        )

        new_amount = st.number_input(
            f"New Amount {id}", min_value=0, step=100, key=f"amount_{id}"
        )

        if st.button(f"Renew {id}"):
            new_start = datetime.now().strftime("%Y-%m-%d")

            c.execute("""
                UPDATE members 
                SET start_date=?, 
                    duration=?, 
                    total_pause_days=0,
                    pause_start=NULL,
                    is_paused=0,
                    fee_paid=1,
                    amount_paid=?
                WHERE id=?
            """, (new_start, renew_duration, new_amount, id))

            conn.commit()
            st.success(f"{name} renewed for {renew_duration} days")

        st.markdown("---")

# -------- BACKUP --------
elif choice == "Backup":
    c.execute("SELECT * FROM members")
    data = c.fetchall()

    df = pd.DataFrame(data, columns=[
        "ID", "Name", "Phone", "Start Date", "Duration",
        "Pause Days", "Pause Start", "Paused", "Fee Paid", "Amount Paid"
    ])

    st.dataframe(df)

    st.download_button(
        "Download CSV",
        df.to_csv(index=False),
        "gym_backup.csv"
    )