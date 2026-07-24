import streamlit as st
import pandas as pd
from database.db import (
    create_tables,
    register_user,
    get_user,
    add_entry,
    get_entries,
    delete_entry
)

create_tables()


from datetime import datetime
from utils.suggestions import get_suggestion
from wordcloud import WordCloud
import matplotlib.pyplot as plt

from utils.auth import hash_password, verify_password
from utils.sentiment import analyze_sentiment
from utils.emotions import detect_emotion
from utils.speech import speech_to_text
from utils.summary import generate_summary
from pdf_utils.pdf_generator import generate_pdf


# ----------------------------------
# PAGE CONFIG
# ----------------------------------

st.set_page_config(
    page_title="AI Personal Diary",
    page_icon="📔",
    layout="wide"
)


# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.stTextArea textarea {
    background-color: #1E1E1E;
    color: white;
}

.stTextInput input {
    background-color: #1E1E1E;
    color: white;
}

h1,h2,h3,h4 {
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SESSION VARIABLES
# ----------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = ""


# ----------------------------------
# TITLE
# ----------------------------------

st.title("📔 AI Personal Diary Analyzer")

st.markdown(
    "Track your emotions, analyze sentiments and visualize your mood."
)

st.divider()


# ----------------------------------
# SIDEBAR
# ----------------------------------

menu = st.sidebar.selectbox(
    "Choose Option",
    [
        "Login",
        "Register"
    ]
)


# ----------------------------------
# REGISTER
# ----------------------------------

if not st.session_state.logged_in:

    if menu == "Register":

        st.subheader("Create Account")

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Register"):

            if username == "" or password == "":
                st.error("Fill all fields")

            elif password != confirm_password:
                st.error("Passwords do not match")

            else:

                hashed_password = hash_password(
                    password
                ).decode()

                success = register_user(
                    username,
                    hashed_password
                )

                if success:

                    st.success(
                        "Registration Successful!"
                    )

                else:

                    st.error(
                        "Username already exists"
                    )


# ----------------------------------
# LOGIN
# ----------------------------------

    elif menu == "Login":

        st.subheader("Login")

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = get_user(
                username
            )

            if user is None:

                st.error(
                    "User not found"
                )

            else:

                stored_password = user[2].encode()

                if verify_password(
                    password,
                    stored_password
                ):

                    st.session_state.logged_in = True
                    st.session_state.user = username

                    st.success(
                        "Login Successful"
                    )

                    st.rerun()

                else:

                    st.error(
                        "Incorrect Password"
                    )
# ----------------------------------
# DASHBOARD
# ----------------------------------

if st.session_state.logged_in:

    st.sidebar.success(
        f"Logged in as {st.session_state.user}"
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.user = ""

        st.rerun()

    st.subheader(
        f"Welcome, {st.session_state.user} 👋"
    )

    st.markdown(
        "Write your thoughts below and let AI analyze them."
    )
    today = datetime.now()

    st.info(
        f"📅 Date: {today.strftime('%d-%m-%Y')} | "
        f"🕒 Time: {today.strftime('%I:%M %p')}"
    )


    st.divider()

    if "voice_text" not in st.session_state:
        st.session_state.voice_text = ""

    if st.button("🎤 Start Recording"):

        with st.spinner("Listening..."):

            text = speech_to_text()

            if "Error:" not in text:
                st.session_state.voice_text = text
            else:
                st.error(text)

    diary_entry = st.text_area(
        "Today's Diary Entry",
        value=st.session_state.voice_text,
        height=250,
        placeholder="Write your thoughts here..."
    )

    if st.button("Analyze & Save Entry"):

        if diary_entry.strip() == "":

            st.warning(
                "Please write something."
            )

        else:

            sentiment = analyze_sentiment(
                diary_entry
            )

            emotion = detect_emotion(
                diary_entry
            )
            summary = generate_summary(
                diary_entry
            )
            add_entry(
                st.session_state.user,
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                diary_entry,
                sentiment,
                emotion
            )

            st.success(
                "Diary Entry Saved!"
            )

            st.info(
                f"Sentiment: {sentiment}"
            )
            st.info(
                f"Emotion: {emotion}"
            )

            # AI INSIGHTS

            stress_level = "Low 🟢"

            if emotion in ["Sad 😢", "Fear 😨"]:
                stress_level = "Medium 🟡"

            if emotion == "Angry 😡":
                stress_level = "High 🔴"

            productivity_score = 8

            if sentiment == "Negative 😞":
                productivity_score = 4

            elif sentiment == "Neutral 😐":
                productivity_score = 6

            st.subheader("🏆 AI Insights")

            st.success(
                f"Today's Mood: {emotion}"
            )

            st.info(
                f"Stress Level: {stress_level}"
            )

            st.info(
                f"Productivity Score: {productivity_score}/10"
            )
            suggestion = get_suggestion(
                emotion
            )

            st.info(
                f"🌤 Suggested Activity: {suggestion}"
            )

            st.success(
                f"✨ Summary: {summary}"
            )

    st.divider()

    st.subheader(
        "Your Diary Entries"
    )

    entries = get_entries(
        st.session_state.user
    )

    user_data = pd.DataFrame(
        entries,
        columns=[
            "ID",
            "User",
            "Date",
            "Entry",
            "Sentiment",
            "Emotion"
        ]
    )
  
    if len(user_data) > 0:

        st.dataframe(
            user_data,
            use_container_width=True
        )

        st.subheader("📄 Export Report")

        if st.button(
            "Generate PDF Report"
        ):

            pdf_file = generate_pdf(
                st.session_state.user,
                entries
            )

            with open(
                pdf_file,
                "rb"
            ) as file:

                st.download_button(
                    label="⬇ Download PDF",
                    data=file,
                    file_name=pdf_file,
                    mime="application/pdf"
                )

    else:

        st.warning(
            "No diary entries found."
        )
# ----------------------------------
# ANALYTICS SECTION
# ----------------------------------

if st.session_state.logged_in:

    entries = get_entries(
        st.session_state.user
    )

    user_data = pd.DataFrame(
        entries,
        columns=[
            "ID",
            "User",
            "Date",
            "Entry",
            "Sentiment",
            "Emotion"
        ]
    )

    if len(user_data) > 0:
        # --------------------------
        # SMART REMINDER
        # --------------------------

        last_date = pd.to_datetime(
            user_data["Date"]
        ).max()

        days_gap = (
            datetime.now() - last_date
        ).days

        if days_gap >= 2:

            st.warning(
                "📔 You haven't written in your diary recently."
            )

        st.divider()

        st.subheader(
            "📊 Diary Analytics"
        )

        # --------------------------
        # MOOD CALENDAR
        # --------------------------

        st.subheader(
            "📅 Mood Calendar"
        )

        calendar_df = user_data[
            ["Date", "Sentiment"]
        ].copy()

        st.dataframe(
            calendar_df,
            use_container_width=True
        )
        # --------------------------
        # STATISTICS
        # --------------------------

        total_entries = len(user_data)

        positive_count = len(
            user_data[
                user_data["Sentiment"]
                ==
                "Positive 😊"
            ]
        )

        negative_count = len(
            user_data[
                user_data["Sentiment"]
                ==
                "Negative 😞"
            ]
        )

        neutral_count = len(
            user_data[
                user_data["Sentiment"]
                ==
                "Neutral 😐"
            ]
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Entries",
            total_entries
        )

        col2.metric(
            "Positive",
            positive_count
        )

        col3.metric(
            "Negative",
            negative_count
        )

        col4.metric(
            "Neutral",
            neutral_count
        )

        # --------------------------
        # MOOD TREND GRAPH
        # --------------------------

        st.subheader(
            "📈 Mood Trend"
        )

        score_map = {
            "Positive 😊": 1,
            "Neutral 😐": 0,
            "Negative 😞": -1
        }

        trend_df = user_data.copy()

        trend_df["MoodScore"] = (
            trend_df["Sentiment"]
            .map(score_map)
        )

        fig, ax = plt.subplots(
            figsize=(8, 4)
        )

        ax.plot(
            range(len(trend_df)),
            trend_df["MoodScore"],
            marker="o"
        )

        ax.set_title(
            "Mood Trend Over Time"
        )

        ax.set_xlabel(
            "Entry Number"
        )

        ax.set_ylabel(
            "Mood Score"
        )

        ax.grid(True)

        st.pyplot(fig)

        # --------------------------
        # MOST COMMON EMOTION
        # --------------------------

        st.subheader(
            "😊 Emotion Summary"
        )

        common_emotion = (
            user_data["Emotion"]
            .mode()[0]
        )

        st.success(
            f"Most Frequent Emotion: {common_emotion}"
        )
        
        # --------------------------
        # WORD CLOUD
        # --------------------------

        st.subheader(
            "☁️ Word Cloud"
        )

        all_text = " ".join(
            user_data["Entry"]
            .astype(str)
        )

        if all_text.strip():

            wordcloud = WordCloud(
                width=1000,
                height=500,
                background_color="black"
            ).generate(
                all_text
            )

            fig2, ax2 = plt.subplots(
                figsize=(10, 5)
            )

            ax2.imshow(
                wordcloud,
                interpolation="bilinear"
            )

            ax2.axis("off")

            st.pyplot(fig2)

        # --------------------------
        # DELETE ENTRY
        # --------------------------

        st.subheader(
            "🗑 Delete Entry"
        )

        options = [
            f"{row['ID']} | {row['Date']}"
            for _, row in user_data.iterrows()
        ]

        if len(options) > 0:

            selected = st.selectbox(
                "Select Entry",
                options
            )

            if st.button(
                "Delete Selected Entry"
            ):

                row_index = int(
                    selected.split("|")[0]
                )

                delete_entry(
                    row_index
                )

                st.success(
                    "Entry Deleted Successfully!"
                )

                st.rerun()