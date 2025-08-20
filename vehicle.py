# vehicle.py
# Defines the Vehicle class

TEMP_LIMIT = 110
FUEL_LIMIT = 15


class Vehicle:
    def __init__(self, id, speed, temperature, fuel):
        """
        Initialize a Vehicle object.
        Args:
            id (str): Vehicle ID
            speed (float): Speed of the vehicle
            temperature (float): Engine temperature
            fuel (float): Fuel level
        """
        self._id = id
        self._speed = float(speed)
        self._temperature = float(temperature)
        self._fuel = float(fuel)

    @property
    def id(self):
        return self._id

    @property
    def speed(self):
        return self._speed

    @property
    def temperature(self):
        return self._temperature

    @property
    def fuel(self):
        return self._fuel

    def __str__(self):
        """Return a string representation of the vehicle."""
        return f"Vehicle {self.id}: Speed={self.speed}, Temp={self.temperature}, Fuel={self.fuel}"

    def check_alerts(self):
        """Return a list of alerts for this vehicle."""
        alerts = []
        if self.temperature >= TEMP_LIMIT:  # boundary included
            alerts.append("Critical Overheating")
        if self.fuel < FUEL_LIMIT:  # boundary case handled
            alerts.append("Low Fuel Warning")
        return alerts
