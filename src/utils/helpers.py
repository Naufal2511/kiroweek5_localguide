import streamlit as st
from typing import Dict, List, Any

def initialize_session_state():
    """Initialize Streamlit session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "user_preferences" not in st.session_state:
        st.session_state.user_preferences = {
            "food_type": "All",
            "budget": "Medium",
            "travel_style": "Tourist"
        }

def add_message(role: str, content: str):
    """Add a message to the chat history"""
    st.session_state.messages.append({
        "role": role,
        "content": content
    })

def format_location_info(location: Dict[str, Any]) -> str:
    """Format location information for display"""
    info = f"**{location.get('name', 'Unknown')}**\n"
    
    if location.get('description'):
        info += f"{location['description']}\n\n"
    
    if location.get('address'):
        info += f"📍 **Address:** {location['address']}\n"
    
    if location.get('timings'):
        info += f"🕒 **Timings:** {location['timings']}\n"
    
    if location.get('price_range'):
        info += f"💰 **Price Range:** {location['price_range']}\n"
    
    if location.get('specialties'):
        info += f"🍽️ **Specialties:** {', '.join(location['specialties'])}\n"
    
    return info

def get_chennai_neighborhoods() -> List[str]:
    """Get list of Chennai neighborhoods"""
    return [
        "T. Nagar", "Mylapore", "Besant Nagar", "Anna Nagar",
        "Adyar", "Velachery", "OMR", "ECR", "Nungambakkam",
        "Alwarpet", "Guindy", "Porur", "Tambaram"
    ]

def get_food_categories() -> List[str]:
    """Get list of food categories"""
    return [
        "South Indian", "Chettinad", "Street Food", "Filter Coffee",
        "Sweets & Desserts", "North Indian", "Chinese", "Continental",
        "Seafood", "Vegetarian", "Non-Vegetarian"
    ]