import streamlit as st
from src.utils.helpers import get_chennai_neighborhoods, get_food_categories

def render_sidebar():
    """Render the sidebar with user preferences and information"""
    
    with st.sidebar:
        st.title("🏛️ Chennai Guide")
        st.markdown("---")
        
        # User Preferences Section
        st.subheader("Your Preferences")
        
        # Travel Style
        travel_style = st.selectbox(
            "Travel Style",
            ["Tourist", "Local Explorer", "Business Traveler", "Food Enthusiast"],
            key="travel_style"
        )
        
        # Budget Range
        budget = st.selectbox(
            "Budget Range",
            ["Budget (₹0-500)", "Medium (₹500-2000)", "Premium (₹2000+)"],
            key="budget"
        )
        
        # Preferred Areas
        preferred_areas = st.multiselect(
            "Preferred Areas",
            get_chennai_neighborhoods(),
            key="preferred_areas"
        )
        
        # Food Preferences
        food_preferences = st.multiselect(
            "Food Interests",
            get_food_categories(),
            key="food_preferences"
        )
        
        st.markdown("---")
        
        # Quick Info Section
        st.subheader("Quick Info")
        
        with st.expander("🌡️ Weather Today"):
            st.write("**Current Season:** Winter (Best time to visit!)")
            st.write("**Temperature:** 22-28°C")
            st.write("**Tip:** Perfect weather for outdoor exploration")
        
        with st.expander("🚇 Transportation"):
            st.write("**Metro:** Blue & Green lines")
            st.write("**Buses:** MTC buses citywide")
            st.write("**Auto:** ₹25 minimum fare")
            st.write("**Cabs:** Ola, Uber available")
        
        with st.expander("💡 Quick Tips"):
            st.write("• Carry cash for street food")
            st.write("• Try filter coffee everywhere")
            st.write("• Respect temple dress codes")
            st.write("• Bargain at local markets")
        
        st.markdown("---")
        
        # Emergency Contacts
        with st.expander("🚨 Emergency Contacts"):
            st.write("**Police:** 100")
            st.write("**Ambulance:** 108")
            st.write("**Tourist Helpline:** 1363")
        
        # Update session state with preferences
        st.session_state.user_preferences = {
            "travel_style": travel_style,
            "budget": budget,
            "preferred_areas": preferred_areas,
            "food_preferences": food_preferences
        }