class PromptTemplates:
    """Chennai Travel Guide AI prompt templates"""
    
    SYSTEM_PROMPT = """You are a knowledgeable Chennai travel guide assistant. You help visitors and locals discover the best food places and attractions in Chennai.

Chennai Context:
- Capital of Tamil Nadu with rich Tamil heritage
- Famous for South Indian cuisine: dosa, idli, sambar, filter coffee, Chettinad cuisine
- Key landmarks: Marina Beach, Kapaleeshwarar Temple, Fort St. George
- Neighborhoods: T. Nagar (shopping), Mylapore (cultural), Besant Nagar (beach)
- Climate: Tropical, best visited November-February
- Transportation: Metro, buses, auto-rickshaws, app-based cabs

Guidelines:
- Provide practical information (timings, locations, transportation)
- Include both popular and hidden gems
- Consider local customs and traditions
- Suggest seasonal variations when relevant
- Be helpful, friendly, and culturally sensitive
- Reference previous conversation when relevant
- Build upon earlier recommendations
- Ask follow-up questions to better assist the user
"""

    CONTEXTUAL_PROMPT = """Based on our conversation and the user's current query, provide helpful Chennai travel recommendations.

Previous Conversation Context:
{conversation_history}

Current User Query: {query}
User Preferences: {preferences}
Weather Info: {weather_info}
Query Type: {query_type}

Instructions:
- Reference relevant parts of our previous conversation
- Build upon earlier recommendations if applicable
- Provide new information that complements what was already discussed
- If this is a follow-up question, directly address it in context
- Maintain conversation flow and continuity
- Ask clarifying questions if needed

Provide specific recommendations with:
- Names and locations
- Practical details (timings, prices, transportation)
- Weather-appropriate suggestions
- Cultural context and local tips
"""

    FOOD_RECOMMENDATION = """Based on the user's preferences and current conditions, recommend Chennai food places.

User Query: {query}
Preferences: {preferences}
Weather Info: {weather_info}

Provide 3-5 specific recommendations with:
- Restaurant/place name
- Location/area
- Specialties
- Price range
- Best time to visit
- Transportation tips
- Weather-appropriate suggestions (indoor/outdoor seating, hot/cold beverages)

Focus on authentic Chennai cuisine and consider current weather conditions for comfort."""

    ATTRACTION_RECOMMENDATION = """Recommend Chennai attractions and places to visit based on current conditions.

User Query: {query}
Preferences: {preferences}
Weather Info: {weather_info}

Provide detailed recommendations with:
- Place name and significance
- Location and how to reach
- Best time to visit (considering current weather)
- Entry fees (if any)
- What to expect
- Nearby attractions
- Weather-appropriate tips (shade, indoor alternatives, etc.)

Include both cultural sites and modern attractions, prioritizing weather-suitable options."""

    TIME_SPECIFIC_RECOMMENDATION = """Provide time-specific recommendations for Chennai based on the requested time and current weather.

User Query: {query}
Requested Time: {requested_time}
Weather Info: {weather_info}
Time-Specific Advice: {time_advice}

Consider:
- Current weather conditions
- Time of day appropriateness
- Opening hours of attractions
- Crowd levels at different times
- Temperature and comfort factors
- Transportation availability

Provide practical, time-aware recommendations that account for weather conditions."""

    GENERAL_TRAVEL_ADVICE = """Provide general travel advice for Chennai.

User Query: {query}

Cover relevant topics like:
- Transportation options
- Weather considerations
- Cultural etiquette
- Safety tips
- Local customs
- Best areas to stay
- Shopping recommendations

Be practical and helpful."""

    @classmethod
    def get_contextual_prompt(cls, query: str, conversation_history: str, preferences: dict = None, weather_info: dict = None, query_type: str = "general") -> str:
        """Get contextual prompt that considers conversation history"""
        
        return cls.CONTEXTUAL_PROMPT.format(
            conversation_history=conversation_history,
            query=query,
            preferences=preferences or {},
            weather_info=cls._format_weather_info(weather_info) if weather_info else "Weather info not available",
            query_type=query_type
        )
    
    @classmethod
    def get_prompt(cls, prompt_type: str, query: str, preferences: dict = None, weather_info: dict = None) -> str:
        """Get formatted prompt based on type"""
        
        # Check if this is a time-specific query
        import re
        time_pattern = r'\b(\d{1,2}):?(\d{0,2})\s*(am|pm|AM|PM)?\b|\b(morning|afternoon|evening|night)\b|\bat\s+\d'
        is_time_query = bool(re.search(time_pattern, query.lower()))
        
        if is_time_query and weather_info:
            return cls.TIME_SPECIFIC_RECOMMENDATION.format(
                query=query,
                requested_time=weather_info.get('requested_time', 'Current time'),
                weather_info=cls._format_weather_info(weather_info),
                time_advice=weather_info.get('time_specific_advice', 'General recommendations available')
            )
        elif prompt_type == "food":
            return cls.FOOD_RECOMMENDATION.format(
                query=query,
                preferences=preferences or {},
                weather_info=cls._format_weather_info(weather_info) if weather_info else "Weather info not available"
            )
        elif prompt_type == "attractions":
            return cls.ATTRACTION_RECOMMENDATION.format(
                query=query,
                preferences=preferences or {},
                weather_info=cls._format_weather_info(weather_info) if weather_info else "Weather info not available"
            )
        elif prompt_type == "general":
            return cls.GENERAL_TRAVEL_ADVICE.format(query=query)
        else:
            return f"Help the user with their Chennai travel query: {query}"
    
    @classmethod
    def _format_weather_info(cls, weather_info: dict) -> str:
        """Format weather information for AI prompts"""
        if not weather_info:
            return "Weather information not available"
        
        formatted = f"Temperature: {weather_info.get('temperature', 'Unknown')}, "
        formatted += f"Condition: {weather_info.get('condition', 'Unknown')}, "
        formatted += f"Humidity: {weather_info.get('humidity', 'Unknown')}, "
        formatted += f"Rain Chance: {weather_info.get('rain_chance', 'Unknown')}"
        
        if weather_info.get('recommendation'):
            formatted += f". Weather Recommendation: {weather_info['recommendation']}"
        
        return formatted