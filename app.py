import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

CSV_FILE = "students.csv"

# -----------------------------
# Load Data
# -----------------------------
def load_data():
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE)
    else:
        df = pd.DataFrame(columns=["ID", "Name", "Math", "Science", "English"])
        df.to_csv(CSV_FILE, index=False)
        return df


# -----------------------------
# Save Data
# -----------------------------
def save_data(df):
    df.to_csv(CSV_FILE, index=False)


# -----------------------------
# App Title
# -----------------------------
st.set_page_config(page_title="Student Management System", page_icon="🎓", layout="wide")

st.title("🎓 Student Marks Management System")

df = load_data()

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "View Students",
        "Add Student",
        "Update Student",
        "Delete Student"
    ]
)

# ==================================================
# VIEW STUDENTS
# ==================================================

if menu == "View Students":

    st.header("Student Records")

    if len(df) == 0:
        st.warning("No student records found.")
    else:

        df["Total"] = (
            df["Math"] +
            df["Science"] +
            df["English"]
        )

        df["Average"] = round(df["Total"] / 3, 2)

        st.dataframe(df, use_container_width=True)

        st.divider()

        col1, col2 = st.columns(2)

        # ---------------- BAR CHART ----------------

        with col1:

            st.subheader("Total Marks")

            chart_data = df.set_index("Name")["Total"]

            st.bar_chart(chart_data)

        # ---------------- LINE CHART ----------------

        with col2:

            st.subheader("Subject Marks")

            line_data = df.set_index("Name")[
                ["Math", "Science", "English"]
            ]

            st.line_chart(line_data)

        st.divider()

        col3, col4 = st.columns(2)

        # ---------------- PIE CHART ----------------

        with col3:

            st.subheader("Average Marks by Subject")

            subject_avg = [
                df["Math"].mean(),
                df["Science"].mean(),
                df["English"].mean()
            ]

            labels = [
                "Math",
                "Science",
                "English"
            ]

            fig, ax = plt.subplots()

            ax.pie(
                subject_avg,
                labels=labels,
                autopct="%1.1f%%",
                startangle=90
            )

            ax.axis("equal")

            st.pyplot(fig)

        # ---------------- TOPPER ----------------

        with col4:

            st.subheader("🏆 Student Ranking")

            ranking = df.sort_values(
                by="Total",
                ascending=False
            )[["Name", "Total", "Average"]]

            st.dataframe(
                ranking.reset_index(drop=True),
                use_container_width=True
            )

# ==================================================
# ADD STUDENT
# ==================================================

elif menu == "Add Student":

    st.header("Add Student")

    sid = st.number_input(
        "Student ID",
        min_value=1,
        step=1
    )

    name = st.text_input("Student Name")

    math = st.slider("Math", 0, 100, 50)

    science = st.slider("Science", 0, 100, 50)

    english = st.slider("English", 0, 100, 50)

    if st.button("Add Student"):

        if sid in df["ID"].values:
            st.error("Student ID already exists.")

        elif name == "":
            st.warning("Enter student name.")

        else:

            new_student = pd.DataFrame({

                "ID": [sid],
                "Name": [name],
                "Math": [math],
                "Science": [science],
                "English": [english]

            })

            df = pd.concat(
                [df, new_student],
                ignore_index=True
            )

            save_data(df)

            st.success("Student added successfully!")

# ==================================================
# UPDATE STUDENT
# ==================================================

elif menu == "Update Student":

    st.header("Update Student Marks")

    if len(df) == 0:

        st.warning("No student records.")

    else:

        sid = st.selectbox(
            "Select Student ID",
            df["ID"]
        )

        student = df[df["ID"] == sid].iloc[0]

        name = st.text_input(
            "Name",
            student["Name"]
        )

        math = st.slider(
            "Math",
            0,
            100,
            int(student["Math"])
        )

        science = st.slider(
            "Science",
            0,
            100,
            int(student["Science"])
        )

        english = st.slider(
            "English",
            0,
            100,
            int(student["English"])
        )

        if st.button("Update Student"):

            df.loc[df["ID"] == sid, "Name"] = name
            df.loc[df["ID"] == sid, "Math"] = math
            df.loc[df["ID"] == sid, "Science"] = science
            df.loc[df["ID"] == sid, "English"] = english

            save_data(df)

            st.success("Student updated successfully!")

# ==================================================
# DELETE STUDENT
# ==================================================

elif menu == "Delete Student":

    st.header("Delete Student")

    if len(df) == 0:

        st.warning("No student records.")

    else:

        sid = st.selectbox(
            "Select Student ID",
            df["ID"]
        )

        student = df[df["ID"] == sid].iloc[0]

        st.write("### Student Details")

        st.write(student)

        if st.button("Delete Student"):

            df = df[df["ID"] != sid]

            save_data(df)

            st.success("Student deleted successfully!")