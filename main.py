# main.py
# Loads vehicle data from CSV, manages fleet, and prints stats/alerts
import csv
from vehicle import Vehicle
from fleet_manager import FleetManager

def load_vehicles_from_csv(filename):
    """Load vehicles from a CSV file and return a list of Vehicle objects."""
    vehicles = []
    try:
        with open(filename, newline='') as csvfile:
            reader = csv.reader(csvfile)
            header = next(reader, None)  # Skip header
            if header is None:
                print("CSV file is empty.")
                return vehicles
            for row_num, row in enumerate(reader, start=2):
                if len(row) != 4:
                    print(f"Skipping row {row_num}: Incorrect number of columns.")
                    continue
                try:
                    vehicle = Vehicle(row[0], row[1], row[2], row[3])
                    vehicles.append(vehicle)
                except ValueError as e:
                    print(f"Skipping row {row_num}: Invalid data ({e})")
    except FileNotFoundError:
        print(f"File not found: {filename}")
    except Exception as e:
        print(f"Error reading file: {e}")
    return vehicles

def main():
    # Change 'vehicles.csv' to your CSV filename if needed
    csv_file = 'vehicles.csv'
    fleet = FleetManager()
    vehicles = load_vehicles_from_csv(csv_file)
    if not vehicles:
        print("No valid vehicle data loaded.")
        return
    for v in vehicles:
        fleet.add_vehicle(v)
        print(v)

    print(f"\nAverage Speed: {fleet.compute_average_speed():.2f}")
    print(f"Average Temperature: {fleet.compute_average_temperature():.2f}")
    print(f"Average Fuel: {fleet.compute_average_fuel():.2f}")
    print("\nAlerts:")
    fleet.check_alerts()

if __name__ == "__main__":
    main()
