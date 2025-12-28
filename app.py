import streamlit as st
from src.utils.config import Config
from src.utils.helpers import initialize_session_state
from src.ui.sidebar import render_sidebar
from src.ui.chat_interface import render_chat_interface, render_quick_actions, render_welcome_message
from src.search.youtube_search import get_youtube_client

# Page configuration
st.set_page_config(
    page_title=Config.APP_TITLE,
    page_icon=Config.APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    """Main application function"""
    
    # Initialize session state
    initialize_session_state()
    
    # Check configuration
    is_valid, message = Config.validate_config()
    if not is_valid:
        st.error(f"Configuration Error: {message}")
        st.info("Please create a .env file with your GROQ_API_KEY. See .env.example for reference.")
        st.stop()
    
    # Title at the very top
    st.title("🏛️ Chennai Travel Guide")
    st.markdown("*Your AI-powered companion for exploring Chennai*")
    
    # Render sidebar
    render_sidebar()
    
    # Create tabs for different sections
    tab1, tab2, tab3 = st.tabs(["💬 Chat Guide", "📍 Quick Info", "🎥 Videos"])
    
    with tab1:
        # Chat interface handles everything - welcome, suggestions, and chat
        render_chat_interface()
    
    with tab2:
        render_quick_info_tab()
    
    with tab3:
        render_videos_tab()

def render_quick_info_tab():
    """Render quick information tab"""
    
    st.subheader("📍 Chennai at a Glance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🏛️ Key Attractions
        - **Marina Beach** - World's 2nd longest urban beach
        - **Kapaleeshwarar Temple** - Ancient Dravidian architecture
        - **Fort St. George** - First British fortress in India
        - **Government Museum** - Rich historical collections
        - **Elliot's Beach** - Clean and peaceful alternative
        """)
        
        st.markdown("""
        ### 🍽️ Must-Try Foods
        - **Filter Coffee** - Aromatic South Indian coffee
        - **Dosa & Idli** - Classic breakfast items
        - **Chettinad Cuisine** - Spicy regional specialties
        - **Street Food** - Marina Beach evening snacks
        - **Sweets** - Mysore pak, Jangiri, Adhirasam
        """)
    
    with col2:
        st.markdown("""
        ### 🚇 Transportation
        - **Metro** - Blue & Green lines (₹10-60)
        - **Buses** - MTC buses citywide (₹5-25)
        - **Auto Rickshaw** - ₹25 minimum + ₹12/km
        - **Cabs** - Ola, Uber available
        - **Airport** - Chennai International (MAA)
        """)
        
        st.markdown("""
        ### 🌡️ Best Time to Visit
        - **Winter (Nov-Feb)** - Pleasant weather, 20-30°C
        - **Summer (Mar-Jun)** - Hot and humid, 28-42°C
        - **Monsoon (Jul-Dec)** - Rainy season, carry umbrella
        - **Festival Season** - Dec-Jan for cultural events
        """)
    
    # Current weather widget
    st.markdown("---")
    st.subheader("🌤️ Current Weather")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Temperature", "26°C", "2°C")
    with col2:
        st.metric("Humidity", "75%", "-5%")
    with col3:
        st.metric("Wind Speed", "15 km/h", "3 km/h")
    with col4:
        st.metric("Condition", "Partly Cloudy", "")

def render_videos_tab():
    """Render videos and multimedia content tab"""
    
    st.subheader("🎥 Chennai Travel Videos")
    
    # Search for different types of videos
    youtube_client = get_youtube_client()
    
    # Food videos
    st.markdown("### 🍽️ Food & Restaurant Videos")
    food_videos = youtube_client.search_chennai_food_videos(max_results=2)
    
    for video in food_videos:
        with st.container():
            col1, col2 = st.columns([1, 3])
            
            with col1:
                if video.get('thumbnail'):
                    st.image(video['thumbnail'], width=150)
                else:
                    st.image("https://via.placeholder.com/150x100?text=Video", width=150)
            
            with col2:
                st.markdown(f"**[{video['title']}]({video['url']})**")
                st.markdown(f"*{video['channel']} • {video.get('duration', 'Unknown')} • {video.get('views', 'Unknown')}*")
                st.markdown(video['description'][:150] + "...")
                if video.get('published'):
                    st.markdown(f"📅 {video['published']}")
            
            st.markdown("---")
    
    # Attraction videos
    st.markdown("### 🏛️ Attractions & Places Videos")
    attraction_videos = youtube_client.search_chennai_attraction_videos(max_results=2)
    
    for video in attraction_videos:
        with st.container():
            col1, col2 = st.columns([1, 3])
            
            with col1:
                if video.get('thumbnail'):
                    st.image(video['thumbnail'], width=150)
                else:
                    st.image("https://via.placeholder.com/150x100?text=Video", width=150)
            
            with col2:
                st.markdown(f"**[{video['title']}]({video['url']})**")
                st.markdown(f"*{video['channel']} • {video.get('duration', 'Unknown')} • {video.get('views', 'Unknown')}*")
                st.markdown(video['description'][:150] + "...")
                if video.get('published'):
                    st.markdown(f"📅 {video['published']}")
            
            st.markdown("---")
    
    # Popular channels
    st.markdown("### 📺 Popular Chennai Travel Channels")
    channels = youtube_client.get_popular_chennai_channels()
    
    for channel in channels:
        with st.expander(f"📺 {channel['name']} - {channel.get('subscriber_count', 'Popular')}"):
            st.markdown(f"**Specialty:** {channel['specialty']}")
            st.markdown(f"**Description:** {channel['description']}")
            if channel.get('channel_url'):
                st.markdown(f"**[Visit Channel]({channel['channel_url']})**")
    
    # Custom video search
    st.markdown("### 🔍 Search Chennai Videos")
    search_query = st.text_input("Search for specific Chennai content:", placeholder="e.g., street food, temples, shopping")
    
    if search_query:
        with st.spinner("Searching videos..."):
            custom_videos = youtube_client.search_chennai_videos(search_query, max_results=3)
            
            for video in custom_videos:
                with st.container():
                    col1, col2 = st.columns([1, 3])
                    
                    with col1:
                        if video.get('thumbnail'):
                            st.image(video['thumbnail'], width=150)
                        else:
                            st.image("https://via.placeholder.com/150x100?text=Video", width=150)
                    
                    with col2:
                        st.markdown(f"**[{video['title']}]({video['url']})**")
                        st.markdown(f"*{video['channel']} • {video.get('duration', 'Unknown')} • {video.get('views', 'Unknown')}*")
                        st.markdown(video['description'][:150] + "...")
                        if video.get('published'):
                            st.markdown(f"📅 {video['published']}")
                    
                    st.markdown("---")
    
    st.info("💡 **Note:** Videos are sourced using free YouTube search. For enhanced features, you can optionally add a YouTube API key to your .env file.")

if __name__ == "__main__":
    main()