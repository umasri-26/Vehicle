# Vehicle Fleet Management System

## Introduction
This project is a Python-based fleet monitoring system that analyzes speed, temperature, and fuel data for multiple vehicles. It leverages Object-Oriented Programming (OOP), file handling, and exception management to provide real-time insights and alerts for a fleet of vehicles. The system reads vehicle data from a CSV file, computes averages, and triggers warnings for critical conditions such as overheating or low fuel.

## System Requirements
- Python 3.8 or higher
- Visual Studio Code (VS Code) or any Python IDE
- `unittest` module (included in Python standard library)

## Explanation of Classes and Functions

### Vehicle Class
- **Attributes:**
  - `id`: Unique identifier for the vehicle
  - `speed`: Current speed of the vehicle
  - `temperature`: Engine temperature
  - `fuel`: Fuel level
- **Key Methods:**
  - `check_alerts()`: Returns a list of alerts based on temperature and fuel thresholds

### FleetManager Class
- **Attributes:**
  - `vehicles`: List of `Vehicle` objects
- **Key Methods:**
  - `average_speed()`: Calculates the average speed of all vehicles
  - `average_temperature()`: Calculates the average temperature
  - `average_fuel()`: Calculates the average fuel level
  - `read_from_csv(filename)`: Reads vehicle data from a CSV file and populates the fleet
  - `generate_alerts()`: Aggregates alerts from all vehicles

### Key Constants
- `MAX_TEMP`: Maximum safe temperature (e.g., 120)
- `MIN_FUEL`: Minimum safe fuel level (e.g., 10)

## Sample Input and Output

### Sample Input (`vehicles.csv`)
```csv
id,speed,temperature,fuel
1,80,90,50
2,90,120,10
3,100,110,15
```

### Expected Output
```
Average Speed: 90.0
Average Temperature: 106.67
Average Fuel: 25.0
Vehicle 2: Critical Overheating
Vehicle 2: Low Fuel Warning
```

- Vehicles with temperature >= 120 trigger "Critical Overheating".
- Vehicles with fuel <= 10 trigger "Low Fuel Warning".

---

For running tests:
```sh
python -m unittest test_fleet_management.py
```

For any issues or contributions, please open an issue or pull request.
