from ecosystem import Ecosystem
from climate import ClimateModel
from wildlife import WildlifeManager
import time

def main():
    # Initialize ecosystem
    ecosystem = Ecosystem(
        location="rub_al_khali",
        size=(1000, 1000)  # 1000x1000 meters
    )
    
    # Initialize climate
    climate = ClimateModel(
        base_temperature=35,
        base_humidity=15,
        wind_speed=15
    )
    
    # Initialize wildlife
    wildlife = WildlifeManager(ecosystem)
    
    # Add species
    wildlife.add_species("oryx", 50)
    wildlife.add_species("gazelle", 100)
    wildlife.add_species("fox", 20)
    
    # Simulation loop
    for day in range(365):
        # Update climate
        temp, humidity, wind = climate.update(day)
        
        # Update ecosystem
        ecosystem.update(temp, humidity, wind)
        
        # Update wildlife
        wildlife.update(temp, humidity)
        
        # Print status every 30 days
        if day % 30 == 0:
            print(f"Day {day}: Temp={temp}°C, Oryx={wildlife.get_population('oryx')}")
        
        time.sleep(0.01)  # Simulate time passing
    
    print("Simulation complete!")

if __name__ == "__main__":
    main()
