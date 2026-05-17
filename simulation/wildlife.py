import numpy as np

class WildlifeManager:
    def __init__(self, ecosystem):
        self.ecosystem = ecosystem
        self.species = {}
    
    def add_species(self, name, population):
        """Add a species to the ecosystem"""
        self.species[name] = {
            "population": population,
            "locations": self._distribute_population(population)
        }
    
    def _distribute_population(self, population):
        """Distribute population across ecosystem"""
        locations = []
        for _ in range(population):
            x = np.random.randint(0, self.ecosystem.size[0])
            y = np.random.randint(0, self.ecosystem.size[1])
            locations.append((x, y))
        return locations
    
    def update(self, temperature, humidity):
        """Update wildlife populations based on conditions"""
        for species_name, data in self.species.items():
            # Survival rate based on temperature and humidity
            survival_rate = 1 - (temperature - 30) / 100
            survival_rate *= (humidity / 20)
            survival_rate = max(0.9, min(1.1, survival_rate))
            
            # Update population
            data["population"] = int(data["population"] * survival_rate)
            
            # Move wildlife towards oasis if conditions are harsh
            if temperature > 40 or humidity < 10:
                self._move_to_oasis(species_name)
    
    def _move_to_oasis(self, species_name):
        """Move wildlife towards oasis"""
        oasis_loc = self.ecosystem.oasis["location"]
        data = self.species[species_name]
        
        new_locations = []
        for x, y in data["locations"]:
            # Move towards oasis
            dx = oasis_loc[0] - x
            dy = oasis_loc[1] - y
            dist = np.sqrt(dx**2 + dy**2)
            
            if dist > 0:
                move_x = int(dx / dist * 10)
                move_y = int(dy / dist * 10)
                new_x = max(0, min(self.ecosystem.size[0], x + move_x))
                new_y = max(0, min(self.ecosystem.size[1], y + move_y))
                new_locations.append((new_x, new_y))
            else:
                new_locations.append((x, y))
        
        data["locations"] = new_locations
    
    def get_population(self, species_name):
        """Get population of a species"""
        return self.species.get(species_name, {}).get("population", 0)
