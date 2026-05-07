#  Gym Management System

A simple local gym management application built using Python, Streamlit, and SQLite.

This project was created to help a gym owner manage member records, membership plans, fee tracking, and pause/resume functionality in a simpler and more organized way.

---

#  Problem Statement

The gym owner was managing member records manually, which became difficult and time-consuming as the number of members increased.

Tracking:
- Which members had paid their fees
- Membership expiry dates
- Paused memberships
- Active and expired plans

was becoming a hectic manual process.

To solve this problem, I developed a lightweight local management system that automates these operations and simplifies daily gym management.

---

#  Purpose of the Project

The goal of this project is to provide a simple and practical management solution for small gyms that do not require complex enterprise-level software.

This system helps:
- Reduce manual work
- Improve membership tracking
- Manage fee/payment status
- Handle pause and renewal functionality
- Maintain organized member records

---

#  Why SQLite?

I chose SQLite because:

- The gym has a relatively small number of members (~200)
- The application is intended for local/offline use
- SQLite requires no separate database server
- It is lightweight, fast, and easy to maintain
- The entire database is stored in a single file (`gym.db`)

For a small-scale local business application, SQLite is a practical and efficient choice.

---

#  Features

##  Member Management
- Add new members
- Store phone numbers
- Assign membership plans

##  Membership Tracking
- Track remaining days
- Expiry alerts
- Active/expired status

##  Pause & Resume Membership
- Pause memberships temporarily
- Resume memberships accurately
- Automatically adjust paused duration

##  Renewal System
- Renew expired memberships
- Assign new plans during renewal

##  Fee & Payment Tracking
- Track payment status
- Store amount paid

## Backup System
- Export member data as CSV

## Search Functionality
- Search members by name or phone number

---

#  Tech Stack

- Python
- Streamlit
- SQLite
- Pandas

---

#  Project Structure

```bash
Gym Management System/
│
├── app.py          # Main Streamlit application
├── db.py           # Database connection and table initialization
├── auth.py         # Login/authentication logic
├── utils.py        # Utility functions and business logic
├── gym.db          # SQLite database file
├── environment/    # Virtual environment
└── README.md
```

---

#  Workflow

```text
User → Streamlit UI → app.py → db.py → SQLite → gym.db
```

- `app.py` handles UI and user interactions
- `db.py` manages database connection and SQL operations
- `auth.py` handles login functionality
- `utils.py` contains helper functions such as membership calculations
- `gym.db` stores all application data

---

# How to Run the Project

## 1. Clone the Repository

```bash
git clone <repository-link>
```

## 2. Navigate to Project Folder

```bash
cd "Gym Management System"
```

## 3. Create Virtual Environment

```bash
python3 -m venv environment
```

## 4. Activate Virtual Environment

### macOS/Linux
```bash
source environment/bin/activate
```

### Windows
```bash
environment\Scripts\activate
```

## 5. Install Dependencies

```bash
pip install streamlit pandas
```

## 6. Run the Application

```bash
streamlit run app.py
```

---

#  Future Improvements

Planned future upgrades include:

- Automated WhatsApp reminders for expiring memberships
- Dashboard analytics
- Monthly revenue tracking
- Cloud database integration
- Multi-user/admin support
- Payment history system
- Mobile-friendly interface

---

# Learning Outcomes

Through this project, I learned:

- Building local business automation tools
- Streamlit application development
- SQLite database integration
- CRUD operations
- Authentication systems
- Business logic implementation
- Project structuring and modular design

---

# Note

This project is intentionally designed as a lightweight local application for small gym businesses and is not intended as a large-scale enterprise management system.
