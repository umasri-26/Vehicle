import unittest
from vehicle import Vehicle
from fleet_manager import FleetManager


class TestVehicle(unittest.TestCase):

    def test_vehicle_overheating(self):
        v = Vehicle("V1", speed=60, temperature=120, fuel=50)
        self.assertIn("Critical Overheating", v.check_alerts())

    def test_vehicle_low_fuel(self):
        v = Vehicle("V2", speed=60, temperature=90, fuel=10)
        self.assertIn("Low Fuel Warning", v.check_alerts())

    def test_vehicle_boundary_temp(self):
        v = Vehicle("V3", speed=50, temperature=110, fuel=40)  # exactly 110
        self.assertIn("Critical Overheating", v.check_alerts())

    def test_vehicle_boundary_fuel(self):
        v = Vehicle("V4", speed=50, temperature=90, fuel=15)  # exactly 15
        self.assertNotIn("Low Fuel Warning", v.check_alerts())


class TestFleetManager(unittest.TestCase):

    def test_average_speed(self):
        v1 = Vehicle("V1", 80, 90, 30)
        v2 = Vehicle("V2", 90, 95, 40)
        v3 = Vehicle("V3", 100, 100, 50)
        fleet = FleetManager([v1, v2, v3])
        self.assertEqual(fleet.compute_average_speed(), 90.0)

    def test_empty_fleet_raises_exception(self):
        with self.assertRaises(Exception):
            FleetManager([])


if __name__ == "__main__":
    unittest.main()
