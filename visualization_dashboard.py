"""
Weather Data Visualization Dashboard
Creates comprehensive visualizations using matplotlib and seaborn
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (15, 10)
plt.rcParams['font.size'] = 10

class WeatherDashboard:
    """Class to create weather data visualizations"""
    
    def __init__(self, data_file='weather_data.csv'):
        """
        Initialize dashboard with data file
        
        Args:
            data_file (str): Path to CSV file with weather data
        """
        if not os.path.exists(data_file):
            raise FileNotFoundError(
                f"❌ Data file '{data_file}' not found. "
                "Please run weather_api.py first to fetch data."
            )
        
        self.df = pd.read_csv(data_file)
        print(f"✅ Loaded data for {len(self.df)} cities")
        
    def create_temperature_comparison(self, ax):
        """Create temperature comparison bar chart"""
        # Sort by temperature for better visualization
        df_sorted = self.df.sort_values('temperature', ascending=False)
        
        # Create bar chart
        bars = ax.bar(range(len(df_sorted)), df_sorted['temperature'], 
                      color=plt.cm.RdYlBu_r(df_sorted['temperature'] / df_sorted['temperature'].max()))
        
        ax.set_xlabel('City', fontweight='bold')
        ax.set_ylabel('Temperature (°C)', fontweight='bold')
        ax.set_title('🌡️ Temperature Comparison Across Cities', fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(range(len(df_sorted)))
        ax.set_xticklabels(df_sorted['city'], rotation=45, ha='right')
        
        # Add value labels on bars
        for i, (bar, temp) in enumerate(zip(bars, df_sorted['temperature'])):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{temp:.1f}°C',
                   ha='center', va='bottom', fontsize=9)
        
        ax.grid(axis='y', alpha=0.3)
        
    def create_weather_distribution(self, ax):
        """Create weather condition distribution pie chart"""
        weather_counts = self.df['weather'].value_counts()
        
        colors = sns.color_palette('Set3', len(weather_counts))
        
        wedges, texts, autotexts = ax.pie(weather_counts.values, 
                                           labels=weather_counts.index,
                                           autopct='%1.1f%%',
                                           colors=colors,
                                           startangle=90,
                                           textprops={'fontsize': 10})
        
        # Make percentage text bold
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title('☁️ Weather Condition Distribution', fontsize=14, fontweight='bold', pad=20)
        
    def create_humidity_pressure_scatter(self, ax):
        """Create humidity vs pressure scatter plot"""
        scatter = ax.scatter(self.df['humidity'], self.df['pressure'],
                           s=self.df['temperature']*10,
                           c=self.df['temperature'],
                           cmap='coolwarm',
                           alpha=0.6,
                           edgecolors='black',
                           linewidth=1)
        
        ax.set_xlabel('Humidity (%)', fontweight='bold')
        ax.set_ylabel('Pressure (hPa)', fontweight='bold')
        ax.set_title('💧 Humidity vs Pressure (size = temperature)', fontsize=14, fontweight='bold', pad=20)
        
        # Add colorbar
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label('Temperature (°C)', fontweight='bold')
        
        # Add city labels
        for idx, row in self.df.iterrows():
            ax.annotate(row['city'], 
                       (row['humidity'], row['pressure']),
                       xytext=(5, 5), textcoords='offset points',
                       fontsize=8, alpha=0.7)
        
        ax.grid(alpha=0.3)
        
    def create_wind_speed_chart(self, ax):
        """Create wind speed horizontal bar chart"""
        df_sorted = self.df.sort_values('wind_speed')
        
        colors = plt.cm.YlOrRd(df_sorted['wind_speed'] / df_sorted['wind_speed'].max())
        bars = ax.barh(range(len(df_sorted)), df_sorted['wind_speed'], color=colors)
        
        ax.set_ylabel('City', fontweight='bold')
        ax.set_xlabel('Wind Speed (m/s)', fontweight='bold')
        ax.set_title('💨 Wind Speed by City', fontsize=14, fontweight='bold', pad=20)
        ax.set_yticks(range(len(df_sorted)))
        ax.set_yticklabels(df_sorted['city'])
        
        # Add value labels
        for i, (bar, speed) in enumerate(zip(bars, df_sorted['wind_speed'])):
            width = bar.get_width()
            ax.text(width, bar.get_y() + bar.get_height()/2.,
                   f'{speed:.1f} m/s',
                   ha='left', va='center', fontsize=9, 
                   bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.7))
        
        ax.grid(axis='x', alpha=0.3)
        
    def create_temperature_range(self, ax):
        """Create temperature range (min/max) chart"""
        df_sorted = self.df.sort_values('temperature')
        
        # Plot min and max temperatures
        x = range(len(df_sorted))
        ax.fill_between(x, df_sorted['temp_min'], df_sorted['temp_max'], 
                        alpha=0.3, color='skyblue', label='Temperature Range')
        ax.plot(x, df_sorted['temperature'], 'o-', color='red', 
               linewidth=2, markersize=8, label='Current Temperature')
        
        ax.set_xlabel('City', fontweight='bold')
        ax.set_ylabel('Temperature (°C)', fontweight='bold')
        ax.set_title('🌡️ Temperature Range (Min/Current/Max)', fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(df_sorted['city'], rotation=45, ha='right')
        ax.legend(loc='upper left')
        ax.grid(alpha=0.3)
        
    def create_humidity_heatmap(self, ax):
        """Create humidity comparison heatmap"""
        # Create a matrix for heatmap
        data_matrix = self.df[['city', 'humidity', 'clouds']].set_index('city')
        
        sns.heatmap(data_matrix.T, annot=True, fmt='.0f', cmap='Blues', 
                   cbar_kws={'label': 'Percentage (%)'}, ax=ax, linewidths=0.5)
        
        ax.set_title('💦 Humidity & Cloud Coverage Heatmap', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylabel('Metric', fontweight='bold')
        ax.set_xlabel('City', fontweight='bold')
        
    def create_comprehensive_dashboard(self, output_file='weather_dashboard.png'):
        """Create comprehensive visualization dashboard"""
        print("\n📊 Creating visualization dashboard...")
        
        # Create figure with subplots
        fig = plt.figure(figsize=(20, 12))
        gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
        
        # Create subplots
        ax1 = fig.add_subplot(gs[0, :2])  # Temperature comparison (wide)
        ax2 = fig.add_subplot(gs[0, 2])   # Weather distribution
        ax3 = fig.add_subplot(gs[1, :2])  # Temperature range (wide)
        ax4 = fig.add_subplot(gs[1, 2])   # Wind speed
        ax5 = fig.add_subplot(gs[2, :2])  # Humidity vs Pressure (wide)
        ax6 = fig.add_subplot(gs[2, 2])   # Humidity heatmap
        
        # Create visualizations
        self.create_temperature_comparison(ax1)
        self.create_weather_distribution(ax2)
        self.create_temperature_range(ax3)
        self.create_wind_speed_chart(ax4)
        self.create_humidity_pressure_scatter(ax5)
        self.create_humidity_heatmap(ax6)
        
        # Add main title
        fig.suptitle('🌍 Weather Data Visualization Dashboard', 
                    fontsize=20, fontweight='bold', y=0.995)
        
        # Add timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        fig.text(0.99, 0.01, f'Generated: {timestamp}', 
                ha='right', va='bottom', fontsize=10, style='italic', alpha=0.7)
        
        # Save figure
        plt.savefig(output_file, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"✅ Dashboard saved to {output_file}")
        
        # Show plot
        plt.show()
        
    def create_individual_charts(self):
        """Create individual chart files"""
        print("\n📈 Creating individual charts...")
        
        charts = [
            (self.create_temperature_comparison, 'temperature_comparison.png'),
            (self.create_weather_distribution, 'weather_distribution.png'),
            (self.create_humidity_pressure_scatter, 'humidity_pressure.png'),
            (self.create_wind_speed_chart, 'wind_speed.png'),
            (self.create_temperature_range, 'temperature_range.png'),
            (self.create_humidity_heatmap, 'humidity_heatmap.png')
        ]
        
        for chart_func, filename in charts:
            fig, ax = plt.subplots(figsize=(12, 8))
            chart_func(ax)
            plt.tight_layout()
            plt.savefig(filename, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            print(f"  ✅ {filename}")
        
        print("\n✅ All individual charts created!")


def main():
    """Main function to create visualizations"""
    try:
        # Create dashboard
        dashboard = WeatherDashboard()
        
        # Create comprehensive dashboard
        dashboard.create_comprehensive_dashboard()
        
        # Create individual charts
        dashboard.create_individual_charts()
        
        print("\n" + "="*60)
        print("🎉 VISUALIZATION COMPLETE!")
        print("="*60)
        print("\nGenerated files:")
        print("  📊 weather_dashboard.png - Comprehensive dashboard")
        print("  📈 Individual chart files (6 charts)")
        print("\n" + "="*60 + "\n")
        
    except FileNotFoundError as e:
        print(f"\n{e}\n")
    except Exception as e:
        print(f"\n❌ Error creating visualizations: {e}\n")


if __name__ == "__main__":
    main()
