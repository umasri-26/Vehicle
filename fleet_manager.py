# fleet_manager.py
# Manages a fleet of Vehicle objects

from vehicle import Vehicle


class FleetManager:
    def __init__(self, vehicles=None):
        """
        Initialize the FleetManager with a list of vehicles.
        Raises an Exception if fleet is empty.
        """
        if vehicles is None:
            vehicles = []
        if not vehicles:
            raise Exception("Fleet cannot be empty")
        self.vehicles = vehicles

    def add_vehicle(self, vehicle):
        """Add a Vehicle object to the fleet."""
        self.vehicles.append(vehicle)

    def compute_average_speed(self):
        """Compute the average speed of all vehicles."""
        return sum(v.speed for v in self.vehicles) / len(self.vehicles)

    def compute_average_temperature(self):
        """Compute the average temperature of all vehicles."""
        return sum(v.temperature for v in self.vehicles) / len(self.vehicles)

    def compute_average_fuel(self):
        """Compute the average fuel level of all vehicles."""
        return sum(v.fuel for v in self.vehicles) / len(self.vehicles)

    def check_alerts(self):
        """Check for alerts across the fleet and print warnings."""
        for v in self.vehicles:
            for alert in v.check_alerts():
                print(f"{alert}: Vehicle {v.id}")
