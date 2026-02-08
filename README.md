# Weather API Integration and Data Visualization

A Python project that fetches real-time weather data from the OpenWeatherMap API and creates comprehensive visualizations using matplotlib and seaborn.

## 🎯 Project Overview

This project demonstrates:
- **API Integration**: Fetching data from OpenWeatherMap API
- **Data Processing**: Using pandas for data manipulation
- **Data Visualization**: Creating beautiful charts with matplotlib and seaborn
- **Error Handling**: Robust error handling for API calls
- **Configuration Management**: Using environment variables for API keys

## 📋 Features

- Fetch weather data for multiple cities simultaneously
- Display temperature, humidity, pressure, wind speed, and weather conditions
- Create 6 different types of visualizations:
  - Temperature comparison bar chart
  - Weather condition distribution pie chart
  - Temperature range visualization
  - Wind speed horizontal bar chart
  - Humidity vs Pressure scatter plot
  - Humidity & cloud coverage heatmap
- Generate comprehensive dashboard with all visualizations
- Export data to CSV and JSON formats

## 🚀 Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get OpenWeatherMap API Key

1. Visit [OpenWeatherMap API](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to API keys section
4. Generate a new API key

### 3. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` file and add your API key:
   ```
   OPENWEATHER_API_KEY=your_actual_api_key_here
   ```

3. (Optional) Customize the cities list:
   ```
   CITIES=London,New York,Tokyo,Paris,Mumbai,Sydney,Dubai,Singapore
   ```

## 📖 Usage

### Step 1: Fetch Weather Data

Run the main script to fetch weather data:

```bash
python weather_api.py
```

This will:
- Fetch weather data for all configured cities
- Display a summary in the console
- Save data to `weather_data.csv` and `weather_data.json`

### Step 2: Create Visualizations

Run the visualization dashboard:

```bash
python visualization_dashboard.py
```

This will:
- Generate a comprehensive dashboard (`weather_dashboard.png`)
- Create 6 individual chart files
- Display the dashboard in a window

## 📊 Output Files

After running both scripts, you'll have:

- `weather_data.csv` - Weather data in CSV format
- `weather_data.json` - Raw API response data
- `weather_dashboard.png` - Comprehensive visualization dashboard
- `temperature_comparison.png` - Temperature bar chart
- `weather_distribution.png` - Weather condition pie chart
- `temperature_range.png` - Min/Max temperature chart
- `wind_speed.png` - Wind speed bar chart
- `humidity_pressure.png` - Humidity vs Pressure scatter plot
- `humidity_heatmap.png` - Humidity & cloud heatmap

## 🛠️ Project Structure

```
weather_api_project/
├── weather_api.py              # Main API integration script
├── visualization_dashboard.py  # Visualization creation script
├── config.py                   # Configuration management
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variable template
├── .env                       # Your API key (create this)
└── README.md                  # This file
```

## 📦 Dependencies

- **requests** - HTTP library for API calls
- **pandas** - Data manipulation and analysis
- **matplotlib** - Plotting library
- **seaborn** - Statistical data visualization
- **python-dotenv** - Environment variable management

## 🎨 Visualization Examples

The dashboard includes:

1. **Temperature Comparison**: Bar chart showing temperature across cities
2. **Weather Distribution**: Pie chart of weather conditions
3. **Temperature Range**: Line chart with min/current/max temperatures
4. **Wind Speed**: Horizontal bar chart of wind speeds
5. **Humidity vs Pressure**: Scatter plot with temperature-based sizing
6. **Humidity Heatmap**: Heatmap showing humidity and cloud coverage

## 🔧 Customization

### Change Cities

Edit the `CITIES` variable in `.env`:
```
CITIES=Berlin,Madrid,Rome,Amsterdam,Vienna
```

### Modify Visualizations

Edit `visualization_dashboard.py` to customize:
- Chart colors
- Plot sizes
- Data displayed
- Chart types

## ⚠️ Troubleshooting

### "API KEY NOT CONFIGURED" Error
- Make sure you've created a `.env` file
- Verify your API key is correct
- Check that there are no extra spaces in the `.env` file

### "City not found" Error
- Verify city names are spelled correctly
- Use English city names
- Try adding country code: `London,GB`

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Use a virtual environment if needed

## 📝 License

This project is created for educational purposes as part of CODTECH internship.

## 👨‍💻 Author

Created for CODTECH Internship - API Integration and Data Visualization Task

---

**Note**: This project uses the free tier of OpenWeatherMap API, which has rate limits. For production use, consider upgrading to a paid plan.
