# Chennai Travel Guide - Project Structure

## Directory Organization

```
chennai-travel-guide/
├── .kiro/
│   └── steering/          # AI assistant guidance documents
├── app.py                 # Main Streamlit application entry point
├── requirements.txt       # Python package dependencies
├── .env                   # Environment variables (not in git)
├── .gitignore            # Git ignore patterns
├── README.md             # Project documentation
├── src/
│   ├── __init__.py
│   ├── ai/
│   │   ├── __init__.py
│   │   ├── groq_client.py    # Groq AI integration
│   │   └── prompt_templates.py # AI prompt templates
│   ├── search/
│   │   ├── __init__.py
│   │   ├── web_search.py     # Web search functionality
│   │   └── youtube_search.py # YouTube content search
│   ├── data/
│   │   ├── __init__.py
│   │   ├── chennai_data.py   # Static Chennai information
│   │   ├── restaurants.json  # Restaurant database
│   │   └── attractions.json  # Attractions database
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── helpers.py        # Utility functions
│   │   └── config.py         # Configuration management
│   └── ui/
│       ├── __init__.py
│       ├── chat_interface.py # Chat UI components
│       └── sidebar.py        # Sidebar components
├── assets/
│   ├── images/           # Chennai images and icons
│   ├── css/             # Custom CSS styles
│   └── data/            # Static data files
└── tests/               # Unit tests (if implemented)
    ├── __init__.py
    ├── test_ai.py
    └── test_search.py
```

## File Naming Conventions
- Use snake_case for Python files and directories
- Use descriptive names that indicate functionality
- Keep module names short but clear
- Use `.py` extension for all Python files

## Code Organization Principles

### Main Application (`app.py`)
- Entry point for Streamlit application
- Minimal code, delegates to modules in `src/`
- Handles page routing and main UI layout

### AI Module (`src/ai/`)
- `groq_client.py`: Groq API integration and client setup
- `prompt_templates.py`: Structured prompts for different use cases

### Search Module (`src/search/`)
- `web_search.py`: Real-time web search for Chennai information
- `youtube_search.py`: YouTube content discovery

### Data Module (`src/data/`)
- Static Chennai information and databases
- JSON files for structured data (restaurants, attractions)
- Data loading and preprocessing functions

### Utils Module (`src/utils/`)
- `helpers.py`: Common utility functions
- `config.py`: Configuration and environment variable handling

### UI Module (`src/ui/`)
- Reusable Streamlit components
- Chat interface and sidebar components

## Import Conventions
- Use absolute imports from project root
- Group imports: standard library, third-party, local modules
- Use `from src.module import function` pattern

## Configuration Management
- Environment variables in `.env` file
- Configuration constants in `src/utils/config.py`
- No hardcoded API keys or sensitive data in code

## Data Storage
- Static data in JSON format in `src/data/`
- Use Streamlit session state for runtime data
- Cache frequently accessed data with `@st.cache_data`

## Asset Organization
- Images and icons in `assets/images/`
- Custom CSS in `assets/css/`
- Static data files in `assets/data/`