import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration management for the Chennai Travel Guide app"""
    
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
    
    # App Settings
    APP_TITLE = "Chennai Travel Guide"
    APP_ICON = "🏛️"
    
    # Groq Settings
    GROQ_MODEL = "llama-3.3-70b-versatile"
    MAX_TOKENS = 1000
    TEMPERATURE = 0.7
    
    # UI Settings
    SIDEBAR_WIDTH = 300
    CHAT_HEIGHT = 400
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        if not cls.GROQ_API_KEY:
            return False, "GROQ_API_KEY is required"
        return True, "Configuration is valid"