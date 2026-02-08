"""
Weather API Integration Script
Fetches weather data from OpenWeatherMap API for multiple cities
"""
import requests
import json
import pandas as pd
from datetime import datetime
import config

class WeatherAPI:
    """Class to handle OpenWeatherMap API interactions"""
    
    def __init__(self, api_key):
        """Initialize with API key"""
        self.api_key = api_key
        self.base_url = config.BASE_URL
        self.units = config.UNITS
        
    def fetch_weather(self, city):
        """
        Fetch weather data for a specific city
        
        Args:
            city (str): Name of the city
            
        Returns:
            dict: Weather data or None if error occurs
        """
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': self.units
            }
            
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.HTTPError as http_err:
            if response.status_code == 401:
                print(f"❌ Authentication Error: Invalid API key")
            elif response.status_code == 404:
                print(f"❌ City '{city}' not found")
            else:
                print(f"❌ HTTP error occurred for {city}: {http_err}")
            return None
            
        except requests.exceptions.RequestException as err:
            print(f"❌ Error occurred for {city}: {err}")
            return None
    
    def fetch_multiple_cities(self, cities):
        """
        Fetch weather data for multiple cities
        
        Args:
            cities (list): List of city names
            
        Returns:
            list: List of weather data dictionaries
        """
        weather_data = []
        
        print(f"\n🌍 Fetching weather data for {len(cities)} cities...\n")
        
        for city in cities:
            city = city.strip()
            print(f"📍 Fetching data for {city}...", end=" ")
            
            data = self.fetch_weather(city)
            
            if data:
                weather_data.append(data)
                temp = data['main']['temp']
                weather = data['weather'][0]['description']
                print(f"✅ {temp}°C, {weather}")
            else:
                print(f"⚠️ Skipped")
        
        return weather_data
    
    def process_weather_data(self, weather_data):
        """
        Process raw weather data into a pandas DataFrame
        
        Args:
            weather_data (list): List of weather data dictionaries
            
        Returns:
            DataFrame: Processed weather data
        """
        processed_data = []
        
        for data in weather_data:
            processed_data.append({
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'temp_min': data['main']['temp_min'],
                'temp_max': data['main']['temp_max'],
                'pressure': data['main']['pressure'],
                'humidity': data['main']['humidity'],
                'weather': data['weather'][0]['main'],
                'weather_description': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'wind_deg': data['wind'].get('wind_deg', 0),
                'clouds': data['clouds']['all'],
                'timestamp': datetime.fromtimestamp(data['dt'])
            })
        
        return pd.DataFrame(processed_data)
    
    def save_data(self, df, filename='weather_data.csv'):
        """
        Save weather data to CSV file
        
        Args:
            df (DataFrame): Weather data
            filename (str): Output filename
        """
        df.to_csv(filename, index=False)
        print(f"\n💾 Data saved to {filename}")
        
    def save_json(self, weather_data, filename='weather_data.json'):
        """
        Save raw weather data to JSON file
        
        Args:
            weather_data (list): Raw weather data
            filename (str): Output filename
        """
        with open(filename, 'w') as f:
            json.dump(weather_data, f, indent=2)
        print(f"💾 Raw data saved to {filename}")


def main():
    """Main function to run the weather API integration"""
    
    # Check if API key is configured
    if not config.API_KEY or config.API_KEY == 'your_api_key_here':
        print("\n" + "="*60)
        print("⚠️  API KEY NOT CONFIGURED")
        print("="*60)
        print("\nPlease follow these steps:")
        print("1. Copy .env.example to .env")
        print("2. Get your free API key from: https://openweathermap.org/api")
        print("3. Add your API key to the .env file")
        print("4. Run this script again")
        print("\n" + "="*60 + "\n")
        return
    
    # Initialize API client
    weather_api = WeatherAPI(config.API_KEY)
    
    # Fetch weather data for configured cities
    weather_data = weather_api.fetch_multiple_cities(config.CITIES)
    
    if not weather_data:
        print("\n❌ No weather data was fetched. Please check your API key and internet connection.")
        return
    
    # Process data into DataFrame
    df = weather_api.process_weather_data(weather_data)
    
    # Display summary
    print("\n" + "="*60)
    print("📊 WEATHER DATA SUMMARY")
    print("="*60)
    print(f"\nTotal cities: {len(df)}")
    print(f"Average temperature: {df['temperature'].mean():.1f}°C")
    print(f"Highest temperature: {df['temperature'].max():.1f}°C in {df.loc[df['temperature'].idxmax(), 'city']}")
    print(f"Lowest temperature: {df['temperature'].min():.1f}°C in {df.loc[df['temperature'].idxmin(), 'city']}")
    print(f"Average humidity: {df['humidity'].mean():.1f}%")
    print(f"Average wind speed: {df['wind_speed'].mean():.1f} m/s")
    
    print("\n" + "="*60)
    print("🌤️  WEATHER CONDITIONS")
    print("="*60)
    print(df[['city', 'temperature', 'weather', 'humidity']].to_string(index=False))
    
    # Save data
    weather_api.save_data(df)
    weather_api.save_json(weather_data)
    
    print("\n✅ Data fetching complete! Run visualization_dashboard.py to create charts.\n")


if __name__ == "__main__":
    main()
