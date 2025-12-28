# Chennai Travel Guide 🏛️

An AI-powered local travel guide application that helps users discover and explore the best food places and attractions in Chennai. Built with Python, Streamlit, and Groq AI.

## Features

- 🤖 **AI Chatbot Guide** - Interactive assistant powered by Groq AI
- 🍽️ **Food Discovery** - Curated restaurant and street food recommendations
- 🏛️ **Attraction Guide** - Must-visit places, temples, and hidden gems
- 🚇 **Transportation Info** - Complete guide to getting around Chennai
- 📱 **User Preferences** - Personalized recommendations based on your style
- 🔍 **Real-time Search** - Live web search using DuckDuckGo (free)
- 🎥 **Video Content** - YouTube video search (no API key required)
- 📰 **Latest Updates** - Current news and trending places

## Quick Start

### Prerequisites

- Python 3.8 or higher (tested with Python 3.13)
- Groq API key (get from [Groq Console](https://console.groq.com))
- Internet connection for real-time search features

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd chennai-travel-guide
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example file
   copy .env.example .env  # Windows
   # or
   cp .env.example .env    # macOS/Linux
   
   # Edit .env file and add your Groq API key (required)
   GROQ_API_KEY=your_groq_api_key_here
   
   # YouTube API key is optional - app works without it
   YOUTUBE_API_KEY=your_youtube_api_key_here  # Optional for enhanced features
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

The app will open in your browser at `http://localhost:8501`

## Usage

### Chat Interface
- Ask questions about Chennai food, attractions, or travel tips
- Get personalized recommendations based on your preferences
- Use quick action buttons for common queries

### Sidebar Preferences
- Set your travel style (Tourist, Local Explorer, etc.)
- Choose budget range
- Select preferred areas and food interests
- View quick tips and emergency contacts

### Example Queries
- "Where can I find the best dosa in Chennai?"
- "What are the must-visit temples?"
- "How do I get from airport to city center?"
- "Recommend some street food places in Mylapore"
- "What's the best time to visit Marina Beach?"

## Project Structure

```
chennai-travel-guide/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Dependencies
├── .env                   # Environment variables
├── src/
│   ├── ai/               # Groq AI integration
│   ├── data/             # Chennai data and databases
│   ├── search/           # Web search functionality
│   ├── ui/               # Streamlit UI components
│   └── utils/            # Utility functions
└── assets/               # Static files
```

## Configuration

### Required Environment Variables
- `GROQ_API_KEY` - Your Groq API key for AI responses

### Optional Environment Variables
- `YOUTUBE_API_KEY` - YouTube Data API key for video recommendations

## Development

### Adding New Features
1. Follow the project structure guidelines in `.kiro/steering/`
2. Use snake_case for file names
3. Add new data to JSON files in `src/data/`
4. Create reusable UI components in `src/ui/`

### Running in Debug Mode
```bash
streamlit run app.py --logger.level debug
```

## Deployment

### Streamlit Cloud
1. Push your code to GitHub
2. Connect your repository to [Streamlit Cloud](https://streamlit.io/cloud)
3. Add environment variables in the Streamlit Cloud dashboard
4. Deploy!

### Local Production
```bash
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes following the coding guidelines
4. Test your changes
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For questions or issues:
- Check the documentation in `.kiro/steering/`
- Open an issue on GitHub
- Contact the development team

---

**Made with ❤️ for Chennai travelers**