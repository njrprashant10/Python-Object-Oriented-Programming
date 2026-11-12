import json
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd
import streamlit as st

# ---------------------------------------------------------------- data layer
DATABASE = Path("school_data.json")  # same file your console app uses


def load_data():
    data = {"students": [], "teachers": []}
    if DATABASE.exists():
        content = DATABASE.read_text().strip()
        if content:
            data.update(json.loads(content))
    return data


def save_data(data):
    DATABASE.write_text(json.dumps(data, indent=4))


def average(grades):
    return sum(grades.values()) / len(grades) if grades else 0.0


# ------------------------------------------------------------ domain classes
class Person(ABC):
    @abstractmethod
    def get_role(self): ...

    @abstractmethod
    def register(self, data, **fields): ...

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email.split("@")[-1]


class Student(Person):
    def get_role(self):
        return "student"

    def register(self, data, name, age, email, roll_no):
        if not name.strip() or not roll_no.strip():
            return False, "Name and roll number are required."
        if not self.validate_email(email):
            return False, "That email doesn't look right. Use a format like name@school.com."
        if any(s["roll_no"] == roll_no for s in data["students"]):
            return False, f"Roll number {roll_no} is already registered."
        data["students"].append(
            {"name": name.strip(), "age": age, "email": email.strip(),
             "roll_no": roll_no.strip(), "grades": {}}
        )
        save_data(data)
        return True, f"{name} is registered."

    def add_grade(self, data, roll_no, subject, marks):
        if not subject.strip():
            return False, "Enter a subject."
        for s in data["students"]:
            if s["roll_no"] == roll_no:
                s["grades"][subject.strip()] = marks
                save_data(data)
                return True, f"Saved {subject.strip()}: {marks:g}"
        return False, "Student not found."


class Teacher(Person):
    def get_role(self):
        return "teacher"

    def register(self, data, name, age, email, subject, emp_id):
        if not name.strip() or not emp_id.strip():
            return False, "Name and employee ID are required."
        if not self.validate_email(email):
            return False, "That email doesn't look right. Use a format like name@school.com."
        if any(t["emp_id"] == emp_id for t in data["teachers"]):
            return False, f"Employee ID {emp_id} is already registered."
        data["teachers"].append(
            {"name": name.strip(), "age": age, "email": email.strip(),
             "subject": subject.strip(), "emp_id": emp_id.strip()}
        )
        save_data(data)
        return True, f"{name} is registered."


student_service, teacher_service = Student(), Teacher()

# ---------------------------------------------------------------- page setup
st.set_page_config(page_title="Schoolroom", page_icon="🎓", layout="wide")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap');

:root {
  --ink: #1f2a44;
  --ink-soft: #55607a;
  --paper: #f5f7fb;
  --line: #dde2ec;
  --pencil: #f2b33d;
  --chalk: #2f7d6b;
}

html, body, [class*="css"], .stApp, button, input, textarea {
  font-family: 'Figtree', sans-serif !important;
}
.stApp { background: var(--paper); color: var(--ink); }
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2.2rem; max-width: 1100px; }

h1, h2, h3 { color: var(--ink); letter-spacing: -0.02em; font-weight: 800; }
h1 { font-size: 2.1rem !important; }

/* sidebar */
section[data-testid="stSidebar"] { background: var(--ink); }
section[data-testid="stSidebar"] * { color: #e8ecf5; }
section[data-testid="stSidebar"] [role="radiogroup"] { gap: 0.15rem; }
section[data-testid="stSidebar"] [role="radiogroup"] label {
  padding: 0.55rem 0.8rem; border-radius: 8px; width: 100%;
}
section[data-testid="stSidebar"] [role="radiogroup"] label:hover { background: rgba(255,255,255,.08); }
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
  background: var(--pencil);
}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) * { color: var(--ink); font-weight: 700; }
section[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child { display: none; }

.brand { font-size: 1.5rem; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 0.2rem; }
.brand-sub { color: #a9b3c9 !important; font-size: 0.85rem; margin-bottom: 1.4rem; }

/* metric tiles */
div[data-testid="stMetric"] {
  background: #fff; border: 1px solid var(--line); border-left: 5px solid var(--pencil);
  border-radius: 10px; padding: 1rem 1.2rem;
}
div[data-testid="stMetric"] label p { color: var(--ink-soft); font-weight: 600; }
div[data-testid="stMetricValue"] { font-weight: 800; color: var(--ink); }

/* forms and tables */
div[data-testid="stForm"] {
  background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 1.4rem;
}
div[data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 10px; overflow: hidden; }

/* buttons */
.stButton > button, div[data-testid="stFormSubmitButton"] > button {
  background: var(--ink); color: #fff; border: 0; border-radius: 8px;
  padding: 0.55rem 1.3rem; font-weight: 700;
}
.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
  background: var(--chalk); color: #fff;
}
.stButton > button:focus-visible, div[data-testid="stFormSubmitButton"] > button:focus-visible {
  outline: 3px solid var(--pencil); outline-offset: 2px;
}

.profile {
  background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 1.2rem 1.4rem;
}
.profile .name { font-size: 1.35rem; font-weight: 800; }
.profile .meta { color: var(--ink-soft); font-size: 0.95rem; line-height: 1.7; }
.pill {
  display: inline-block; background: #fdf1d6; color: #7a5300; border-radius: 99px;
  padding: 0.15rem 0.7rem; font-weight: 700; font-size: 0.85rem;
}
</style>
""",
    unsafe_allow_html=True,
)

data = load_data()

# ------------------------------------------------------------------- sidebar
with st.sidebar:
    st.markdown('<div class="brand">🎓 Schoolroom</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-sub">Students, teachers and grades</div>', unsafe_allow_html=True)
    page = st.radio(
        "Navigate",
        ["Overview", "Students", "Teachers", "Add student", "Add teacher", "Enter grades"],
        label_visibility="collapsed",
    )


def students_df():
    return pd.DataFrame(
        [
            {
                "Roll no": s["roll_no"],
                "Name": s["name"],
                "Age": s["age"],
                "Email": s["email"],
                "Subjects": len(s["grades"]),
                "Average": round(average(s["grades"]), 1),
            }
            for s in data["students"]
        ]
    )


def student_label(s):
    return f"{s['roll_no']} · {s['name']}"


# ------------------------------------------------------------------ overview
if page == "Overview":
    st.title("Overview")

    all_marks = [m for s in data["students"] for m in s["grades"].values()]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Students", len(data["students"]))
    c2.metric("Teachers", len(data["teachers"]))
    c3.metric("Grades recorded", len(all_marks))
    c4.metric("School average", f"{sum(all_marks) / len(all_marks):.1f}" if all_marks else "–")

    st.write("")
    if not data["students"]:
        st.info("No students yet. Add your first student from the sidebar.")
    else:
        left, right = st.columns([3, 2], gap="large")

        with left:
            st.subheader("Average by subject")
            by_subject = {}
            for s in data["students"]:
                for subj, m in s["grades"].items():
                    by_subject.setdefault(subj, []).append(m)
            if by_subject:
                chart = pd.DataFrame(
                    {"Average": {k: sum(v) / len(v) for k, v in by_subject.items()}}
                )
                st.bar_chart(chart, color="#2f7d6b", height=300)
            else:
                st.caption("Grades will show up here once you enter some.")

        with right:
            st.subheader("Top students")
            df = students_df()
            top = df[df["Subjects"] > 0].sort_values("Average", ascending=False).head(5)
            if top.empty:
                st.caption("No graded students yet.")
            else:
                st.dataframe(
                    top[["Name", "Average"]],
                    hide_index=True,
                    use_container_width=True,
                    column_config={
                        "Average": st.column_config.ProgressColumn(
                            "Average", min_value=0, max_value=100, format="%.1f"
                        )
                    },
                )

# ------------------------------------------------------------------ students
elif page == "Students":
    st.title("Students")
    if not data["students"]:
        st.info("No students yet. Add one from the sidebar.")
    else:
        query = st.text_input("Search", placeholder="Search by name or roll number")
        df = students_df()
        if query:
            q = query.lower()
            df = df[
                df["Name"].str.lower().str.contains(q) | df["Roll no"].str.lower().str.contains(q)
            ]
        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True,
            column_config={
                "Average": st.column_config.ProgressColumn(
                    "Average", min_value=0, max_value=100, format="%.1f"
                )
            },
        )

        st.subheader("Student profile")
        options = {student_label(s): s for s in data["students"]}
        chosen = options[st.selectbox("Choose a student", list(options))]

        info, grades_col = st.columns([2, 3], gap="large")
        with info:
            avg = average(chosen["grades"])
            st.markdown(
                f"""
<div class="profile">
  <div class="name">{chosen['name']}</div>
  <div class="meta">
    Roll no: {chosen['roll_no']}<br>
    Age: {chosen['age']}<br>
    Email: {chosen['email']}<br><br>
    <span class="pill">Average {avg:.1f}</span>
  </div>
</div>""",
                unsafe_allow_html=True,
            )
        with grades_col:
            if chosen["grades"]:
                st.bar_chart(
                    pd.DataFrame({"Marks": chosen["grades"]}), color="#f2b33d", height=240
                )
            else:
                st.caption("No grades yet. Use Enter grades to add some.")

        with st.expander("Remove this student"):
            confirm = st.checkbox(f"Yes, permanently remove {chosen['name']}", key="del_stu")
            if st.button("Remove student", disabled=not confirm):
                data["students"] = [s for s in data["students"] if s is not chosen]
                save_data(data)
                st.toast(f"Removed {chosen['name']}", icon="🗑️")
                st.rerun()

# ------------------------------------------------------------------ teachers
elif page == "Teachers":
    st.title("Teachers")
    if not data["teachers"]:
        st.info("No teachers yet. Add one from the sidebar.")
    else:
        query = st.text_input("Search", placeholder="Search by name or subject")
        df = pd.DataFrame(data["teachers"]).rename(
            columns={"name": "Name", "age": "Age", "email": "Email",
                     "subject": "Subject", "emp_id": "Employee ID"}
        )[["Employee ID", "Name", "Subject", "Age", "Email"]]
        if query:
            q = query.lower()
            df = df[
                df["Name"].str.lower().str.contains(q) | df["Subject"].str.lower().str.contains(q)
            ]
        st.dataframe(df, hide_index=True, use_container_width=True)

        with st.expander("Remove a teacher"):
            options = {f"{t['emp_id']} · {t['name']}": t for t in data["teachers"]}
            chosen = options[st.selectbox("Teacher", list(options))]
            confirm = st.checkbox(f"Yes, permanently remove {chosen['name']}", key="del_teach")
            if st.button("Remove teacher", disabled=not confirm):
                data["teachers"] = [t for t in data["teachers"] if t is not chosen]
                save_data(data)
                st.toast(f"Removed {chosen['name']}", icon="🗑️")
                st.rerun()

# --------------------------------------------------------------- add student
elif page == "Add student":
    st.title("Add student")
    with st.form("student_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        name = c1.text_input("Full name")
        roll_no = c2.text_input("Roll number")
        email = c1.text_input("Email")
        age = c2.number_input("Age", min_value=3, max_value=100, value=14, step=1)
        submitted = st.form_submit_button("Register student")
    if submitted:
        ok, msg = student_service.register(data, name, int(age), email, roll_no)
        (st.success if ok else st.error)(msg)

# --------------------------------------------------------------- add teacher
elif page == "Add teacher":
    st.title("Add teacher")
    with st.form("teacher_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        name = c1.text_input("Full name")
        emp_id = c2.text_input("Employee ID")
        email = c1.text_input("Email")
        subject = c2.text_input("Subject taught")
        age = c1.number_input("Age", min_value=18, max_value=100, value=30, step=1)
        submitted = st.form_submit_button("Register teacher")
    if submitted:
        ok, msg = teacher_service.register(data, name, int(age), email, subject, emp_id)
        (st.success if ok else st.error)(msg)

# -------------------------------------------------------------- enter grades
elif page == "Enter grades":
    st.title("Enter grades")
    if not data["students"]:
        st.info("Add a student first, then you can enter grades.")
    else:
        options = {student_label(s): s for s in data["students"]}
        with st.form("grade_form"):
            chosen = options[st.selectbox("Student", list(options))]
            c1, c2 = st.columns(2)
            known = sorted({subj for s in data["students"] for subj in s["grades"]})
            subject = c1.text_input("Subject", placeholder=", ".join(known[:3]) or "e.g. Math")
            marks = c2.number_input("Marks (0–100)", min_value=0.0, max_value=100.0,
                                    value=0.0, step=0.5)
            submitted = st.form_submit_button("Save grade")
        if submitted:
            ok, msg = student_service.add_grade(data, chosen["roll_no"], subject, marks)
            if ok:
                st.toast(msg, icon="✅")
                st.rerun()
            else:
                st.error(msg)

        st.subheader("Recorded grades")
        view = options[st.selectbox("Show grades for", list(options), key="grade_preview")]
        if view["grades"]:
            st.dataframe(
                pd.DataFrame(
                    [{"Subject": k, "Marks": v} for k, v in view["grades"].items()]
                ),
                hide_index=True,
                use_container_width=True,
            )
        else:
            st.caption(f"{view['name']} has no grades yet.")