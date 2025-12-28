import requests
import streamlit as st
from typing import List, Dict
from duckduckgo_search import DDGS
from bs4 import BeautifulSoup

class WebSearchClient:
    """Web search client using DuckDuckGo for real-time Chennai information"""
    
    def __init__(self):
        self.ddgs = DDGS()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def search_chennai_info(self, query: str, max_results: int = 5) -> List[Dict]:
        """Search for Chennai-related information using DuckDuckGo"""
        
        try:
            # Add Chennai context to the search query
            search_query = f"Chennai {query} travel guide restaurants attractions"
            
            # Perform DuckDuckGo search
            results = list(self.ddgs.text(search_query, max_results=max_results))
            
            formatted_results = []
            for result in results:
                formatted_result = {
                    "title": result.get('title', 'No title'),
                    "url": result.get('href', ''),
                    "snippet": result.get('body', 'No description available'),
                    "source": self._extract_domain(result.get('href', ''))
                }
                formatted_results.append(formatted_result)
            
            return formatted_results
            
        except Exception as e:
            st.warning(f"Web search temporarily unavailable: {str(e)}")
            return self._get_fallback_results(query)
    
    def search_chennai_news(self, max_results: int = 3) -> List[Dict]:
        """Search for latest Chennai news and updates"""
        
        try:
            search_query = "Chennai latest news tourism attractions restaurants 2024"
            results = list(self.ddgs.news(search_query, max_results=max_results))
            
            formatted_results = []
            for result in results:
                formatted_result = {
                    "title": result.get('title', 'No title'),
                    "url": result.get('url', ''),
                    "snippet": result.get('body', 'No description available'),
                    "date": result.get('date', 'Recent'),
                    "source": result.get('source', 'News Source')
                }
                formatted_results.append(formatted_result)
            
            return formatted_results
            
        except Exception as e:
            st.warning(f"News search temporarily unavailable: {str(e)}")
            return []
    
    def get_trending_places(self) -> List[Dict]:
        """Get trending places and attractions in Chennai"""
        
        try:
            search_query = "Chennai trending places 2024 popular attractions new restaurants"
            results = list(self.ddgs.text(search_query, max_results=3))
            
            trending = []
            for result in results:
                place_info = {
                    "name": result.get('title', 'Trending Place'),
                    "type": "Attraction",
                    "trend_reason": "Popular in recent searches",
                    "description": result.get('body', 'No description available')[:150] + "...",
                    "url": result.get('href', '')
                }
                trending.append(place_info)
            
            return trending
            
        except Exception as e:
            # Fallback to static trending data
            return [
                {
                    "name": "ECR Beach Road",
                    "type": "Scenic Drive",
                    "trend_reason": "Popular for weekend getaways",
                    "description": "Coastal road with beaches, resorts, and seafood restaurants"
                },
                {
                    "name": "Phoenix MarketCity",
                    "type": "Shopping Mall",
                    "trend_reason": "New stores and dining options",
                    "description": "Large mall with international brands and food court"
                },
                {
                    "name": "Mahabalipuram",
                    "type": "Heritage Site",
                    "trend_reason": "UNESCO World Heritage site nearby",
                    "description": "Ancient temples and rock sculptures, 1 hour from Chennai"
                }
            ]
    
    def get_weather_info(self) -> Dict:
        """Get current weather information for Chennai using web search"""
        
        try:
            search_query = "Chennai weather today temperature humidity rain forecast"
            results = list(self.ddgs.text(search_query, max_results=2))
            
            if results:
                weather_text = ' '.join([r.get('body', '') for r in results])
                
                # Enhanced parsing for weather info
                weather_info = {
                    "temperature": self._extract_temperature(weather_text),
                    "condition": self._extract_condition(weather_text),
                    "humidity": self._extract_humidity(weather_text),
                    "wind": self._extract_wind(weather_text),
                    "rain_chance": self._extract_rain_chance(weather_text),
                    "uv_index": self._extract_uv_index(weather_text),
                    "recommendation": self._generate_weather_recommendation(weather_text),
                    "source": results[0].get('title', 'Weather Source'),
                    "timestamp": "Current"
                }
            else:
                weather_info = self._get_default_weather()
            
            return weather_info
            
        except Exception as e:
            return self._get_default_weather()
    
    def get_time_specific_weather_advice(self, time_query: str) -> Dict:
        """Get weather advice for specific time-based queries"""
        
        current_weather = self.get_weather_info()
        
        # Extract time from query
        import re
        time_match = re.search(r'(\d{1,2}):?(\d{0,2})\s*(am|pm|AM|PM)?', time_query)
        
        if time_match:
            hour = int(time_match.group(1))
            minute = int(time_match.group(2)) if time_match.group(2) else 0
            period = time_match.group(3).lower() if time_match.group(3) else None
            
            # Convert to 24-hour format
            if period == 'pm' and hour != 12:
                hour += 12
            elif period == 'am' and hour == 12:
                hour = 0
            
            # Generate time-specific advice
            advice = self._get_time_specific_advice(hour, current_weather)
            
            return {
                **current_weather,
                "time_specific_advice": advice,
                "requested_time": f"{hour:02d}:{minute:02d}",
                "is_time_query": True
            }
        
        return {
            **current_weather,
            "time_specific_advice": "General weather-based recommendations available",
            "is_time_query": False
        }
    
    def _extract_domain(self, url: str) -> str:
        """Extract domain name from URL"""
        try:
            from urllib.parse import urlparse
            return urlparse(url).netloc
        except:
            return "Web Source"
    
    def _extract_temperature(self, text: str) -> str:
        """Extract temperature from weather text"""
        import re
        temp_match = re.search(r'(\d+)°?[CF]', text)
        if temp_match:
            return f"{temp_match.group(1)}°C"
        return "26°C"
    
    def _extract_condition(self, text: str) -> str:
        """Extract weather condition from text"""
        conditions = ['sunny', 'cloudy', 'rainy', 'stormy', 'clear', 'overcast', 'humid', 'hot']
        text_lower = text.lower()
        
        for condition in conditions:
            if condition in text_lower:
                return condition.title()
        return "Partly Cloudy"
    
    def _extract_humidity(self, text: str) -> str:
        """Extract humidity from weather text"""
        import re
        humidity_match = re.search(r'(\d+)%?\s*humidity', text.lower())
        if humidity_match:
            return f"{humidity_match.group(1)}%"
        return "75%"
    
    def _extract_wind(self, text: str) -> str:
        """Extract wind speed from weather text"""
        import re
        wind_match = re.search(r'(\d+)\s*km/h|(\d+)\s*mph', text.lower())
        if wind_match:
            speed = wind_match.group(1) or wind_match.group(2)
            return f"{speed} km/h"
        return "15 km/h"
    
    def _extract_rain_chance(self, text: str) -> str:
        """Extract rain chance from weather text"""
        import re
        rain_match = re.search(r'(\d+)%?\s*rain|(\d+)%?\s*chance', text.lower())
        if rain_match:
            chance = rain_match.group(1) or rain_match.group(2)
            return f"{chance}%"
        return "20%"
    
    def _extract_uv_index(self, text: str) -> str:
        """Extract UV index from weather text"""
        import re
        uv_match = re.search(r'uv\s*(\d+)', text.lower())
        if uv_match:
            return uv_match.group(1)
        return "Moderate"
    
    def _generate_weather_recommendation(self, weather_text: str) -> str:
        """Generate weather-based recommendation"""
        text_lower = weather_text.lower()
        
        if 'rain' in text_lower or 'shower' in text_lower:
            return "Rainy weather - perfect for indoor attractions like museums or covered markets!"
        elif 'hot' in text_lower or 'humid' in text_lower:
            return "Hot weather - consider air-conditioned malls, early morning beach visits, or indoor dining!"
        elif 'cool' in text_lower or 'pleasant' in text_lower:
            return "Perfect weather for outdoor exploration - temples, beaches, and walking tours!"
        else:
            return "Good weather for most outdoor activities!"
    
    def _get_time_specific_advice(self, hour: int, weather: Dict) -> str:
        """Generate time-specific advice based on hour and weather"""
        
        temp_num = int(weather.get('temperature', '26°C').replace('°C', ''))
        condition = weather.get('condition', '').lower()
        rain_chance = int(weather.get('rain_chance', '20%').replace('%', ''))
        
        # Time-based recommendations
        if 5 <= hour <= 8:  # Early morning
            if temp_num < 25:
                return "Perfect time for Marina Beach walk or temple visits - cool and peaceful!"
            else:
                return "Good time for outdoor activities before it gets too hot."
        
        elif 9 <= hour <= 11:  # Morning
            if 'rain' in condition or rain_chance > 60:
                return "Rainy morning - visit Government Museum, Express Avenue Mall, or covered markets."
            else:
                return "Great time for temple visits, Fort St. George, or outdoor sightseeing."
        
        elif 12 <= hour <= 15:  # Afternoon
            if temp_num > 32 or 'hot' in condition:
                return "Hot afternoon - perfect for air-conditioned restaurants, malls, or indoor attractions. Try Saravana Bhavan for lunch!"
            elif 'rain' in condition:
                return "Rainy afternoon - ideal for food courts, covered markets, or museum visits."
            else:
                return "Good time for indoor dining and shopping. Avoid direct sun exposure."
        
        elif 16 <= hour <= 18:  # Evening
            if 'rain' in condition:
                return "Rainy evening - cozy time for filter coffee at indoor cafes or covered food streets."
            else:
                return "Perfect evening time for Marina Beach, Elliot's Beach, or outdoor dining!"
        
        elif 19 <= hour <= 22:  # Night
            return "Great time for dinner at local restaurants, night markets, or evening temple visits."
        
        else:  # Late night/early morning
            return "Most attractions are closed. Consider 24-hour restaurants or plan for tomorrow!"
    
    def _get_default_weather(self) -> Dict:
        """Get default weather info when search fails"""
        return {
            "temperature": "26°C",
            "condition": "Partly Cloudy",
            "humidity": "75%",
            "wind": "15 km/h",
            "recommendation": "Perfect weather for outdoor activities!"
        }
    
    def _get_fallback_results(self, query: str) -> List[Dict]:
        """Fallback results when search fails"""
        return [
            {
                "title": f"Chennai {query} - Local Guide",
                "url": "#",
                "snippet": f"Discover the best {query} options in Chennai with local recommendations and insider tips.",
                "source": "Local Guide"
            },
            {
                "title": f"Best {query} in Chennai 2024",
                "url": "#",
                "snippet": f"Updated guide to {query} in Chennai with current information and reviews.",
                "source": "Travel Guide"
            }
        ]

@st.cache_resource  # Changed from cache_data to cache_resource
def get_web_search_client():
    """Get cached web search client"""
    return WebSearchClient()