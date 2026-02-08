"""
Configuration file for Weather API Integration
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_KEY = os.getenv('OPENWEATHER_API_KEY', '')
BASE_URL = 'https://api.openweathermap.org/data/2.5/weather'

# Cities to fetch weather data for
CITIES = os.getenv('CITIES', 'London,New York,Tokyo,Paris,Mumbai,Sydney,Dubai,Singapore').split(',')

# API Parameters
UNITS = 'metric'  # Use metric units (Celsius, meters/sec, etc.)
