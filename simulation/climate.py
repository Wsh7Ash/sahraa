import numpy as np

class ClimateModel:
    def __init__(self, base_temperature, base_humidity, wind_speed):
        self.base_temperature = base_temperature
        self.base_humidity = base_humidity
        self.base_wind_speed = wind_speed
        self.day = 0
    
    def update(self, day):
        """Update climate for given day"""
        self.day = day
        
        # Seasonal variation
        seasonal_temp = 10 * np.sin(2 * np.pi * day / 365)
        seasonal_humidity = 5 * np.cos(2 * np.pi * day / 365)
        
        # Daily variation
        daily_temp = 5 * np.sin(2 * np.pi * day / 7)
        
        # Random events (sandstorms)
        sandstorm = 0
        if np.random.random() < 0.02:  # 2% chance of sandstorm
            sandstorm = 20
        
        temperature = self.base_temperature + seasonal_temp + daily_temp + sandstorm
        humidity = self.base_humidity + seasonal_humidity - sandstorm * 0.5
        wind_speed = self.base_wind_speed + sandstorm * 2
        
        return temperature, max(0, humidity), wind_speed
