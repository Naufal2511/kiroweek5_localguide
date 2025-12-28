import streamlit as st
from src.ai.groq_client import get_groq_client
from src.utils.helpers import add_message
from src.search.web_search import get_web_search_client
from src.search.youtube_search import get_youtube_client

def render_chat_interface():
    """Render the main chat interface with input at bottom of chat thread"""
    
    # Show welcome message and quick actions only if no conversation has started
    if not st.session_state.messages:
        render_welcome_message()
        
        # Quick action buttons (only shown before conversation starts)
        quick_query = render_quick_actions()
        
        if quick_query:
            # If a quick action was clicked, add it to chat and process
            add_message("user", quick_query)
            process_user_query(quick_query)
            st.rerun()
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input at the bottom of the chat thread - always visible
    if prompt := st.chat_input("Ask me about Chennai - food, places to visit, or travel tips!", key="main_chat_input"):
        # Add user message to chat
        add_message("user", prompt)
        
        # Process and display the conversation
        process_user_query(prompt)
        
        # Rerun to update the chat display
        st.rerun()

def process_user_query(prompt: str):
    """Process user query and generate response"""
    
    # Display user message immediately
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get AI response with conversation context
    with st.chat_message("assistant"):
        with st.spinner("Finding the best recommendations for you..."):
            # Get Groq client
            groq_client = get_groq_client()
            
            # Classify query type
            query_type = groq_client.classify_query(prompt)
            
            # Get user preferences
            preferences = st.session_state.get("user_preferences", {})
            
            # Get weather information for time-specific or weather-related queries
            weather_info = None
            if should_get_weather_info(prompt, query_type):
                web_client = get_web_search_client()
                if is_time_specific_query(prompt):
                    weather_info = web_client.get_time_specific_weather_advice(prompt)
                else:
                    weather_info = web_client.get_weather_info()
            
            # Get AI response with conversation context
            response = groq_client.get_response_with_context(
                prompt, 
                st.session_state.messages[:-1],  # Exclude the current message
                query_type, 
                preferences, 
                weather_info
            )
            
            # Display response
            st.markdown(response)
            
            # Show weather context if used
            if weather_info and weather_info.get('is_time_query'):
                with st.expander("🌤️ Weather Context Used", expanded=False):
                    st.markdown(f"**Current Weather:** {weather_info.get('temperature')} - {weather_info.get('condition')}")
                    st.markdown(f"**Time-Specific Advice:** {weather_info.get('time_specific_advice')}")
                    if weather_info.get('rain_chance'):
                        st.markdown(f"**Rain Chance:** {weather_info.get('rain_chance')}")
            
            # Add real-time search results if relevant
            if should_show_search_results(prompt):
                render_search_results(prompt, query_type)
            
            # Add assistant message to chat
            add_message("assistant", response)

def should_get_weather_info(query: str, query_type: str) -> bool:
    """Determine if weather information should be fetched"""
    weather_keywords = ["weather", "hot", "cold", "rain", "sunny", "time", "am", "pm", "now", "today"]
    time_keywords = ["at", "around", "morning", "afternoon", "evening", "night"]
    
    return (query_type == "time_specific" or 
            any(keyword in query.lower() for keyword in weather_keywords) or
            any(keyword in query.lower() for keyword in time_keywords))

def is_time_specific_query(query: str) -> bool:
    """Check if query contains specific time references"""
    import re
    time_pattern = r'\b(\d{1,2}):?(\d{0,2})\s*(am|pm|AM|PM)?\b'
    return bool(re.search(time_pattern, query))

def should_show_search_results(query: str) -> bool:
    """Determine if search results should be shown"""
    search_keywords = ["latest", "new", "recent", "trending", "current", "news", "update"]
    return any(keyword in query.lower() for keyword in search_keywords)

def render_search_results(query: str, query_type: str):
    """Render real-time search results"""
    
    try:
        web_client = get_web_search_client()
        
        # Get web search results
        with st.expander("🔍 Latest Information from Web", expanded=False):
            search_results = web_client.search_chennai_info(query, max_results=3)
            
            if search_results:
                for result in search_results:
                    st.markdown(f"**[{result['title']}]({result['url']})**")
                    st.markdown(f"*Source: {result['source']}*")
                    st.markdown(result['snippet'])
                    st.markdown("---")
            else:
                st.info("No recent web results found.")
        
        # Get YouTube videos if it's about food or attractions
        if query_type in ["food", "attractions"]:
            with st.expander("🎥 Related Videos", expanded=False):
                youtube_client = get_youtube_client()
                videos = youtube_client.search_chennai_videos(query, max_results=2)
                
                for video in videos:
                    col1, col2 = st.columns([1, 3])
                    
                    with col1:
                        if video['thumbnail']:
                            st.image(video['thumbnail'], width=120)
                    
                    with col2:
                        st.markdown(f"**[{video['title']}]({video['url']})**")
                        st.markdown(f"*{video['channel']} • {video.get('duration', 'Unknown')} • {video.get('views', 'Unknown')}*")
                        st.markdown(video['description'][:100] + "...")
                    
                    st.markdown("---")
        
    except Exception as e:
        st.warning("Search results temporarily unavailable.")

def render_quick_actions():
    """Render reduced quick action buttons for common queries"""
    
    st.subheader("💡 Quick Suggestions")
    st.markdown("*Click any button to start a conversation*")
    
    # Reduced to 6 most essential suggestions
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🍽️ Best Food Places", use_container_width=True):
            return "What are the best food places in Chennai for authentic South Indian cuisine?"
    
    with col2:
        if st.button("🏛️ Must-Visit Attractions", use_container_width=True):
            return "What are the must-visit attractions and places in Chennai?"
    
    with col3:
        if st.button("🚇 Getting Around", use_container_width=True):
            return "How do I get around Chennai? What are the best transportation options?"
    
    # Second row with 3 more essential options
    col4, col5, col6 = st.columns(3)
    
    with col4:
        if st.button("☕ Filter Coffee Spots", use_container_width=True):
            return "Where can I find the best filter coffee in Chennai?"
    
    with col5:
        if st.button("🕐 Where to go now?", use_container_width=True):
            return "Where can I go in Chennai right now? What would be good considering the current time and weather?"
    
    with col6:
        if st.button("🌤️ Weather-Based Tips", use_container_width=True):
            return "What should I do in Chennai today based on the current weather conditions?"
    
    return None

def render_welcome_message():
    """Render compact welcome message for new users"""
    
    if not st.session_state.messages:
        st.markdown("""
        **Welcome to Chennai Travel Guide!** 🏛️ I'm your AI-powered travel assistant with real-time information and conversation memory.
        
        **I can help you with:**
        - 🍽️ Food recommendations and restaurants
        - 🏛️ Attractions, temples, and places to visit  
        - 🚇 Transportation and getting around
        - 🌤️ Weather-based suggestions and timing
        - 📈 Latest trends and current information
        
        Just ask me anything about Chennai!
        """)
        
        # Add welcome message to chat history
        add_message("assistant", "Welcome to Chennai! I'm here to help you discover the best food places and attractions in the city. I'll remember our conversation and provide personalized recommendations. What would you like to explore first?")