import streamlit as st
from groq import Groq
from src.utils.config import Config
from src.ai.prompt_templates import PromptTemplates

class GroqClient:
    """Groq AI client for Chennai travel recommendations"""
    
    def __init__(self):
        self.client = None
        self.initialize_client()
    
    def initialize_client(self):
        """Initialize Groq client with API key"""
        try:
            if Config.GROQ_API_KEY:
                self.client = Groq(api_key=Config.GROQ_API_KEY)
            else:
                st.error("Groq API key not found. Please set GROQ_API_KEY in your .env file.")
        except Exception as e:
            st.error(f"Failed to initialize Groq client: {str(e)}")
    
    def get_response_with_context(self, query: str, conversation_history: list, prompt_type: str = "general", preferences: dict = None, weather_info: dict = None) -> str:
        """Get AI response with conversation context"""
        
        if not self.client:
            return "AI service is not available. Please check your API key configuration."
        
        try:
            # Format conversation history for context
            context_str = self._format_conversation_history(conversation_history)
            
            # Get contextual prompt
            user_prompt = PromptTemplates.get_contextual_prompt(
                query, context_str, preferences, weather_info, prompt_type
            )
            
            # Create messages with conversation history
            messages = [{"role": "system", "content": PromptTemplates.SYSTEM_PROMPT}]
            
            # Add recent conversation history (last 6 messages to stay within token limits)
            recent_history = conversation_history[-6:] if len(conversation_history) > 6 else conversation_history
            for msg in recent_history:
                messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
            
            # Add current query
            messages.append({"role": "user", "content": user_prompt})
            
            # Get response from Groq
            response = self.client.chat.completions.create(
                model=Config.GROQ_MODEL,
                messages=messages,
                max_tokens=Config.MAX_TOKENS,
                temperature=Config.TEMPERATURE
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}. Please try again."
    
    def _format_conversation_history(self, conversation_history: list) -> str:
        """Format conversation history for context"""
        if not conversation_history:
            return "This is the start of our conversation."
        
        # Get last few exchanges for context
        recent_messages = conversation_history[-4:] if len(conversation_history) > 4 else conversation_history
        
        formatted_history = []
        for msg in recent_messages:
            role = "User" if msg["role"] == "user" else "Assistant"
            formatted_history.append(f"{role}: {msg['content'][:200]}...")
        
        return "\n".join(formatted_history)
    def get_response(self, query: str, prompt_type: str = "general", preferences: dict = None, weather_info: dict = None) -> str:
        """Get AI response for travel query with weather context (legacy method)"""
        
        if not self.client:
            return "AI service is not available. Please check your API key configuration."
        
        try:
            # Get appropriate prompt with weather context
            user_prompt = PromptTemplates.get_prompt(prompt_type, query, preferences, weather_info)
            
            # Create messages
            messages = [
                {"role": "system", "content": PromptTemplates.SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ]
            
            # Get response from Groq
            response = self.client.chat.completions.create(
                model=Config.GROQ_MODEL,
                messages=messages,
                max_tokens=Config.MAX_TOKENS,
                temperature=Config.TEMPERATURE
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}. Please try again."
    
    def classify_query(self, query: str) -> str:
        """Classify the type of travel query"""
        query_lower = query.lower()
        
        food_keywords = ["food", "restaurant", "eat", "cuisine", "dosa", "idli", "coffee", "meal", "lunch", "dinner"]
        attraction_keywords = ["visit", "see", "temple", "beach", "museum", "attraction", "place", "go to"]
        time_keywords = ["time", "am", "pm", "morning", "afternoon", "evening", "night", "now", "today"]
        
        if any(keyword in query_lower for keyword in food_keywords):
            return "food"
        elif any(keyword in query_lower for keyword in attraction_keywords):
            return "attractions"
        elif any(keyword in query_lower for keyword in time_keywords):
            return "time_specific"
        else:
            return "general"

# Create global instance
@st.cache_resource
def get_groq_client():
    """Get cached Groq client instance"""
    return GroqClient()