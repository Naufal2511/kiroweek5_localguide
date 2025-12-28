# Chennai Travel Guide - Technical Stack

## Core Technologies
- **Python**: Primary programming language
- **Streamlit**: Web application framework for the user interface
- **Groq**: AI/LLM service for intelligent travel recommendations
- **Web Search Tools**: For real-time information and trends
- **YouTube API**: For travel content and video recommendations (if implemented)

## Key Libraries & Dependencies
- `streamlit`: Web app framework
- `groq`: AI service integration
- `requests`: HTTP requests for web search and APIs
- `python-dotenv`: Environment variable management
- `streamlit-chat`: Enhanced chat interface components
- `duckduckgo-search`: Free web search functionality
- `beautifulsoup4`: HTML parsing for web content
- `youtube-search-python`: Free YouTube video search

## Project Structure
```
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (API keys)
├── src/
│   ├── ai/               # AI and Groq integration
│   ├── search/           # Web search functionality
│   ├── data/             # Chennai data and content
│   └── utils/            # Utility functions
└── assets/               # Images, icons, and static files
```

## Environment Variables
Create a `.env` file with:
```
GROQ_API_KEY=your_groq_api_key
YOUTUBE_API_KEY=your_youtube_api_key (optional)
```

## Common Commands

### Development Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
# Start Streamlit development server
streamlit run app.py

# Run with specific port
streamlit run app.py --server.port 8501
```

### Development Commands
```bash
# Install new package and update requirements
pip install package_name
pip freeze > requirements.txt

# Run with debug mode
streamlit run app.py --logger.level debug
```

## Development Guidelines
- Use Streamlit's session state for maintaining chat history
- Implement proper error handling for API calls
- Cache expensive operations using `@st.cache_data`
- Follow Python PEP 8 style guidelines
- Keep API keys secure in environment variables
- Use Streamlit components for enhanced UI elements

## Deployment Considerations
- Streamlit Cloud for easy deployment
- Ensure all dependencies are in requirements.txt
- Set up environment variables in deployment platform
- Consider rate limiting for API calls