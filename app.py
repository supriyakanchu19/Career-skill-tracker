import streamlit as st
import sqlite3
from career_data import career_data

# ---------------- DATABASE CONNECTION ---------------- #

conn = sqlite3.connect(
    "career_tracker.db",
    check_same_thread=False
)

cursor = conn.cursor()
conn = sqlite3.connect(
    "career_tracker.db",
    check_same_thread=False
)

cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    name TEXT PRIMARY KEY,
    career_goal TEXT,
    skills TEXT,
    certifications TEXT,
    projects TEXT,
    progress INTEGER
)
""")

conn.commit()

# ---------------- PAGE SETTINGS ---------------- #

st.set_page_config(
    page_title="Career Growth Tracker",
    page_icon="🚀",
    layout="centered"
)

# ---------------- APP TITLE ---------------- #

st.title(" Career Growth Tracker")

st.write(
    "Track your career progress, skills, certifications, projects and learning resources."
)

# ---------------- USER DETAILS ---------------- #

st.header(" User Details")

name = st.text_input("Enter Your Name")

# ---------------- CAREER GOAL ---------------- #

goal_options = ["Choose Option"] + list(career_data.keys())

goal = st.selectbox(
    " Select Career Goal",
    goal_options,
    index=0
)

if goal == "Choose Option":

    st.warning("Please select a career goal.")

    st.stop()

# ---------------- REQUIRED SKILLS ---------------- #

st.header(" Required Skills")

required_skills = career_data[goal]["skills"]

st.info(
    "Select the skills you already know."
)

selected_skills = st.multiselect(
    "Select Your Skills",
    required_skills
)

# ---------------- PROJECTS ---------------- #

st.header(" Recommended Projects")

recommended_projects = career_data[goal]["projects"]

st.write(
    "These are recommended projects. "
    "You can also add your own custom projects."
)

selected_projects = st.multiselect(
    "Completed Recommended Projects",
    recommended_projects
)

custom_project = st.text_input(
    " Add Your Own Project"
)

# ---------------- CERTIFICATIONS ---------------- #

st.header(" Recommended Certifications")

free_certs = career_data[goal]["certifications"]["free"]

paid_certs = career_data[goal]["certifications"]["paid"]

st.subheader("FREE Certifications")

for cert in free_certs:

    st.write("✅", cert)

st.subheader("PAID Certifications")

for cert in paid_certs:

    st.write("💰", cert)

all_certs = free_certs + paid_certs

st.write(
    "You can also add certifications outside recommendations."
)

selected_certs = st.multiselect(
    "Completed Recommended Certifications",
    all_certs
)

custom_cert = st.text_input(
    " Add Your Own Certification"
)

# ---------------- YOUTUBE CHANNELS ---------------- #

st.header(" Beginner Friendly YouTube Channels")

youtube_channels = career_data[goal]["youtube"]

st.write(
    "Best beginner-friendly channels to learn step by step."
)

for channel in youtube_channels:

    st.write("🎥", channel)

# ---------------- PROGRESS ---------------- #

total_skills = len(required_skills)

completed_skills = len(selected_skills)

progress = int(
    (completed_skills / total_skills) * 100
)

# ---------------- PROGRESS BAR ---------------- #

st.header(" Career Progress")

st.progress(progress)

st.write(f"Career Readiness: {progress}%")

# ---------------- LEVEL ---------------- #

if progress <= 30:

    st.error("Beginner Level")

elif progress <= 70:

    st.warning("Intermediate Level")

else:

    st.success("Advanced Level ")

# ---------------- MISSING SKILLS ---------------- #

missing_skills = []

for skill in required_skills:

    if skill not in selected_skills:

        missing_skills.append(skill)

# ---------------- SUGGESTIONS ---------------- #

st.header(" Suggestions To Improve")

if len(missing_skills) == 0:

    st.success("All required skills completed!")

else:

    st.write("Skills To Learn:")

    for skill in missing_skills:

        st.write("📌", skill)

# ---------------- MOTIVATION ---------------- #

if progress < 50:

    st.info(
        "Keep Learning  You are improving step by step."
    )

elif progress < 80:

    st.info(
        "Great Progress You are getting closer to your goal."
    )

else:

    st.success(
        "Excellent You are career ready!"
    )

# ---------------- SAVE / UPDATE ---------------- #

st.header(" Save Or Update Progress")

if st.button("Save / Update Data"):

    if name == "":

        st.warning("Please enter your name.")

    else:

        # ---------------- CUSTOM PROJECTS ---------------- #

        final_projects = selected_projects.copy()

        if custom_project != "":

            final_projects.append(custom_project)

        # ---------------- CUSTOM CERTIFICATIONS ---------------- #

        final_certs = selected_certs.copy()

        if custom_cert != "":

            final_certs.append(custom_cert)

        # ---------------- NA HANDLING ---------------- #

        skills_data = (
            ", ".join(selected_skills)
            if selected_skills else "NA"
        )

        projects_data = (
            ", ".join(final_projects)
            if final_projects else "NA"
        )

        certs_data = (
            ", ".join(final_certs)
            if final_certs else "NA"
        )

        # ---------------- CHECK USER EXISTS ---------------- #

        cursor.execute(
            "SELECT * FROM users WHERE name=?",
            (name,)
        )

        existing_user = cursor.fetchone()

        # ---------------- UPDATE USER ---------------- #

        if existing_user:

            cursor.execute(
                """
                UPDATE users
                SET
                    career_goal=?,
                    skills=?,
                    certifications=?,
                    projects=?,
                    progress=?
                WHERE name=?
                """,
                (
                    goal,
                    skills_data,
                    certs_data,
                    projects_data,
                    progress,
                    name
                )
            )

            conn.commit()

            st.success("✅ User Data Updated Successfully!")

        # ---------------- INSERT USER ---------------- #

        else:

            cursor.execute(
                """
                INSERT INTO users (

                    name,
                    career_goal,
                    skills,
                    certifications,
                    projects,
                    progress

                )

                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    name,
                    goal,
                    skills_data,
                    certs_data,
                    projects_data,
                    progress
                )
            )

            conn.commit()

            st.success("✅ Data Saved Successfully!")

# ---------------- VIEW USER DATA ---------------- #

st.header(" View User Progress")

search_name = st.text_input(
    "Enter Name To View Progress"
)

if st.button("View User Data"):

    cursor.execute(
        "SELECT * FROM users WHERE name=?",
        (search_name,)
    )

    user = cursor.fetchone()

    if user:

        st.success("User Found ✅")

        st.write(f" Name: {user[0]}")
        st.write(f" Goal: {user[1]}")
        st.write(f" Skills: {user[2]}")
        st.write(f" Certifications: {user[3]}")
        st.write(f" Projects: {user[4]}")
        st.write(f" Progress: {user[5]}%")

    else:

        st.error("❌ User Not Found")

# ---------------- SHOW ALL USERS ---------------- #

st.header(" All Stored Users")

cursor.execute("SELECT * FROM users")

all_users = cursor.fetchall()

st.dataframe(
    all_users,
    use_container_width=True
)

# ---------------- DELETE USER ---------------- #

st.header(" Delete User Data")

delete_name = st.text_input(
    "Enter Name To Delete"
)

if st.button("Delete User"):

    cursor.execute(
        "DELETE FROM users WHERE name=?",
        (delete_name,)
    )

    conn.commit()

    st.warning(
        f"{delete_name} deleted successfully!"
    )

# ---------------- CLOSE DATABASE ---------------- #

conn.close()
