import streamlit as st
import pandas as pd
from datetime import datetime
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history


if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False

# welcome section
if not st.session_state.tracker_started:
    st.title("welcome to AI Wate tracker")
    st.markdown("""
Track your daily gydration with help of AI Assiatan.

""")
    if st.button("start tracking"):
        st.session_state.tracker_started = True
        st.rerun()

    else:
        st.title("Ai water tracker dashboard")

        # sidebar intake
        st.header("Log Your Water Intak")
        user_id = st.sidebar.text_input("User Id", value='user_123')
        intake_ml = st.sidebar.number_input('Water intake ml', min_value=0, step=100)

        if st.sidebar.button("submit"):
            if user_id:
                log_intake(user_id, intake_ml)
                st.success(f'Logged {intake_ml} ml for {user_id}')

                agent = WaterIntakeAgent()
                feedback = agent.analyze_intake(intake_ml)
                st.info('Hydration anaylyze : {}'.format(feedback))
            else:
                st.error("Please enter user id")

        # intake history
        # divider
        st.header("water intake history")
        if user_id:
            history = get_intake_history(user_id)
            if history:
                dates = [datetime.strptime(row[1], "%Y-%m-%d").date() for row in history]
                values = [row[0] for row  in history]

                df = pd.DataFrame({
                    "date": dates,
                    "intake_ml": values
                })
                st.dataframe(df)
                st.line_chart(df, x="date", y="intake_ml")
            else:
                st.warning("No intake history found")
