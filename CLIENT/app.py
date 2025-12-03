import streamlit as st
from pages import results
from pages import chatbot
from pages import history
from pages import weather 
from pages import home  # ✅ import your home page module
from utils.api_client import get_weather
from components.sidebar import render_sidebar

#render_sidebar()

# Page configuration
st.set_page_config(page_title="AI Plant Health Scanner", layout="wide")

# Sidebar navigation
menu = st.sidebar.radio("📍 Navigation", [
    "Home", "Results", "Chatbot", "History", "Weather Insights"
])

# Page routing
if menu == "Home":
    home.render()  # ✅ calls your SCAN button page

elif menu == "Results":
    results.render()

elif menu == "Chatbot":
    st.title("🤖 Smart Plant Chatbot")
    st.write("Chat with the AI assistant by clicking the Chatbot tab up there.")

elif menu == "History":
    history.render()

elif menu == "Weather Insights":
    weather.render()
#elif menu == "Logout":
 #   st.title("👋 You have logged out successfully.")
