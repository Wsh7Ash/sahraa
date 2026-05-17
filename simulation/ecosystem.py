import numpy as np

class Ecosystem:
    def __init__(self, location, size):
        self.location = location
        self.size = size
        self.dunes = self._initialize_dunes()
        self.oasis = self._initialize_oasis()
        self.vegetation = self._initialize_vegetation()
    
    def _initialize_dunes(self):
        """Initialize sand dunes with realistic patterns"""
        width, height = self.size
        dunes = np.zeros((height, width))
        
        # Create sine wave pattern for dunes
        for y in range(height):
            for x in range(width):
                dunes[y, x] = 10 + 5 * np.sin(x / 50) + 3 * np.cos(y / 30)
        
        return dunes
    
    def _initialize_oasis(self):
        """Initialize oasis with water table"""
        return {
            "water_level": 80,  # percentage
            "location": (500, 500),  # center
            "radius": 100
        }
    
    def _initialize_vegetation(self):
        """Initialize vegetation density map"""
        width, height = self.size
        vegetation = np.zeros((height, width))
        
        # Higher vegetation near oasis
        for y in range(height):
            for x in range(width):
                dist_to_oasis = np.sqrt((x - 500)**2 + (y - 500)**2)
                vegetation[y, x] = max(0, 1 - dist_to_oasis / 300)
        
        return vegetation
    
    def update(self, temperature, humidity, wind_speed):
        """Update ecosystem state based on climate"""
        # Update oasis water level based on humidity
        self.oasis["water_level"] = min(100, self.oasis["water_level"] + humidity * 0.1)
        self.oasis["water_level"] = max(0, self.oasis["water_level"] - temperature * 0.05)
        
        # Update vegetation based on water and temperature
        growth_rate = (self.oasis["water_level"] / 100) * (1 - temperature / 50)
        self.vegetation = np.clip(self.vegetation + growth_rate * 0.01, 0, 1)
        
        # Move dunes based on wind
        shift = int(wind_speed / 10)
        self.dunes = np.roll(self.dunes, shift, axis=1)
    
    def get_state(self):
        """Return current ecosystem state"""
        return {
            "dune_height": np.mean(self.dunes),
            "oasis_water": self.oasis["water_level"],
            "vegetation_density": np.mean(self.vegetation)
        }
