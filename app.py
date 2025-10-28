import streamlit as st
from datetime import date
from main import generate_itinerary

# ------------------ Page Configuration ------------------ #
st.set_page_config(
    page_title="🌍 AI Trip Planner (Gemini + Serper)",
    layout="wide",
    page_icon="🧭",
)

# ------------------ Header ------------------ #
st.title("🧭 AI Travel Itinerary Planner")
st.caption("✨ Powered by Gemini reasoning & Serper real-time search")

st.markdown("---")
st.header("🧳 Tell me about your trip")

# ------------------ Trip Input Form ------------------ #
with st.form("trip_form"):
    col1, col2 = st.columns(2)
    with col1:
        dest = st.text_input("🌆 Destination (City, Country)", "Tokyo, Japan")
        start_date = st.date_input("📅 Start Date", min_value=date.today())
        end_date = st.date_input("🏁 End Date", min_value=date.today())
    with col2:
        days = st.number_input("🕓 Number of Days", min_value=1, max_value=30, value=5)
        vacation_type = st.selectbox("🎭 Type of Vacation", ["romantic", "adventure", "relax", "culture", "other"])
        budget = st.selectbox("💰 Budget Level", ["cheap", "mid", "luxury"])
    interests = st.text_area("💡 Your Interests (comma separated)", "food, nightlife, nature")

    submitted = st.form_submit_button("🚀 Generate Itinerary")

# ------------------ Itinerary Generation ------------------ #
if submitted:
    prefs = {
        "destination": dest,
        "start_date": str(start_date),
        "end_date": str(end_date),
        "num_days": int(days),
        "vacation_type": vacation_type,
        "budget": budget,
        "interests": [i.strip() for i in interests.split(",") if i.strip()],
    }

    with st.spinner("🧠 Thinking and planning your trip... Please wait ⏳"):
        try:
            result = generate_itinerary(prefs)
            st.success("✅ Itinerary Generated Successfully!")

            trip = result.get("trip", {})
            itinerary = result.get("itinerary", [])
            news = result.get("news_and_events", [])

            # ------------------ Trip Summary ------------------ #
            with st.container():
                st.markdown("### ✈️ Trip Overview")
                st.markdown(
                    f"""
                    **Destination:** {trip.get('destination', '')}  
                    **Dates:** {trip.get('start_date', '')} → {trip.get('end_date', '')}  
                    **Days:** {trip.get('num_days', '')}  
                    **Type:** {trip.get('vacation_type', '').title()}  
                    **Budget:** {trip.get('budget', '').title()}  
                    """
                )

            st.markdown("---")

            # ------------------ Daily Itinerary ------------------ #
            st.subheader("📅 Day-by-Day Itinerary")
            for day_info in itinerary:
                with st.expander(f"🗓️ Day {day_info['day']}: {day_info['title']} — {day_info['date']}"):
                    st.markdown(f"**Summary:** {day_info['summary']}")
                    for act in day_info["activities"]:
                        with st.container():
                            st.markdown(
                                f"""
                                🕒 **{act['time'].title()} — {act['name']}**  
                                📍 *{act['location']}*  
                                💸 *{act['estimated_cost']}*  
                                ⏱️ *{act['duration_minutes']} mins*  
                                📝 {act['description']}
                                """
                            )
                            st.markdown("---")

            # ------------------ News & Events ------------------ #
            if news:
                st.markdown("### 📰 Local News & Events")
                for n in news:
                    st.markdown(f"**🗓️ {n['date']}**")
                    if n.get("local_events"):
                        for ev in n["local_events"]:
                            st.markdown(
                                f"🎉 **{ev['name']}** — {ev['description']}  \n📍 *{ev['location']}*"
                            )
                    else:
                        st.markdown("No major local events found.")
                    st.markdown("---")

            # ------------------ Metadata ------------------ #
            if "metadata" in result:
                st.markdown("### ⚙️ Agent Reasoning Summary")
                meta = result["metadata"]
                st.json(meta)

        except Exception as e:
            st.error(f"❌ Failed to generate itinerary: {e}")
