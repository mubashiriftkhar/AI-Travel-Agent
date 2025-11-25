import streamlit as st
from datetime import date
from orchestrator import orchstrator

from SummarizeTravel import results
import asyncio
import time

# -----------------------------
# Page config & theme
# -----------------------------
st.set_page_config(
    page_title="AI Travel Agent",
    page_icon="🌴",
    layout="wide",
)

# Custom CSS for travel theme
st.markdown("""
<style>
body {
    background: linear-gradient(to bottom right, #e6f7ff, #ffffff);
}
.sidebar .sidebar-content {
    background-color: #f0f8ff;
}
h1, h2, h3 {
    color: #0077b6;
    font-family: 'Trebuchet MS', sans-serif;
}
.stButton button {
    background-color: #0096c7;
    color: white;
    border-radius: 12px;
    font-size: 16px;
    padding: 10px 20px;
}
.stButton button:hover {
    background-color: #0077b6;
}
.required label::after {
    content:" *";
    color: red;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.title("🌍 AI Travel Agent")
st.write("Your personal assistant for planning dream trips ✈️🏖️")

# -----------------------------
# User Query Section
# -----------------------------
st.header("📝 Plan Your Trip")

# Compulsory Fields
query = st.text_area("What kind of trip would you like? *", 
                     placeholder="E.g., Plan me a one month Bali trip in October...")

col1, col2, col3 = st.columns(3)
with col1:
    departure = st.text_input("Departure City *", placeholder="New York")
with col2:
    destination = st.text_input("Destination *", placeholder="Bali")
with col3:
    travelers = st.number_input("Number of Travelers *", min_value=1, value=1)

col4, col5 = st.columns(2)
with col4:
    start_date = st.date_input("Start Date *", date.today())
with col5:
    end_date = st.date_input("End Date *", date.today())
col6=st.columns(1)[0]   
with col6:
    round_trip = st.checkbox("Round Trip", value=True)
budget = st.number_input("💰 Budget *", min_value=100.0, value=2000.0, step=100.0)
currency = st.selectbox("Currency *", ["USD", "EUR", "PKR", "GBP", "JPY"])

# Optional Fields
predefined_activities = ["Beaches", "Mountains", "City Tours", "Adventure", "Museums", "Food", "Romantic Dinner"]

# Multiselect for predefined activities
selected_activities = st.multiselect("🎯 Activities", predefined_activities)

# Allow user to type custom activities
custom_activity = st.text_input("➕ Add Custom Activity")

# Combine both
activities = selected_activities.copy()
if custom_activity:
    activities.append(custom_activity)
accommodation = st.selectbox("🏨 Accommodation", ["Hotel", "Resort", "Airbnb", "Hostel"])
transportation = st.selectbox("🚗 Transportation", ["Flight", "Train", "Car"])
food = st.multiselect("🍽️ Food Preferences", 
                      ["Halal", "Vegan", "Vegetarian", "Seafood", "Local Cuisine"])

# -----------------------------
# State Build
# -----------------------------
trip_state = {
    "query": query.strip(),
    "userProfile": {
        "departure": departure.strip() if departure else None,
        "destination": destination.strip() if destination else None,
        "roundTrip":round_trip,
        "travelers": travelers,
        "dates": f"{start_date} to {end_date}",
        "budget": budget,
        "currency": currency,
        "interests": activities,
        "accommodation": accommodation,
        "transportation": transportation,
        "food_preferences": food
    },
    "weather": {},
    "transportOptions": [],
    "hotels": [],
    "activities": [],
    "planner_decision": [],
    "planner_reason": "",
    "results": "",
}

# -----------------------------
# Submit
# -----------------------------
if st.button("🚀 Generate Trip Plan"):
    # Check compulsory fields
    if not query or not departure or not destination or not travelers or not start_date or not end_date or not budget or not currency:
        st.error("⚠️ Please fill all necessary fields before generating plan.")
    else:
       

        # st.success("✅ Trip plan generated!")

        st.subheader("📌 Trip Details")
        st.markdown(f"""
        - **Destination:** {destination}
        - **Departure:** {departure}
        - **Dates:** {start_date} → {end_date}
        - **Round Trip:** {round_trip}
        - **Travelers:** {travelers}
        - **Budget:** {budget} {currency}
        - **Accommodation:** {accommodation}
        - **Transportation:** {transportation}
        - **Food:** {', '.join(food) if food else 'No preference'}
        - **Activities:** {', '.join(activities) if activities else 'Not specified'}
        """)
        start_time = time.time()
        with st.spinner("🤖 AI is planning your trip..."):
                orch=orchstrator()
                output=orch.execute(state=trip_state)

        end_time = time.time()  # Record end time
        elapsed_time = end_time - start_time
        st.write(f"Thought for {elapsed_time:.4f} seconds")    
        st.subheader("📌 AI Suggested Plan")
        final_output = asyncio.run(results(output))

        # st.write(response["results"])  # Show AI-generated plan
        # st.markdown(final_output)
      

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown("🌴 **AI Travel Agent** – Making your journeys smarter and easier 🚀")
