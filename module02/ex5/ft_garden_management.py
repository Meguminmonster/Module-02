class GardenError(Exception):
    """Base exception for garden management."""
    pass


class WaterError(GardenError):
    """Exception for watering issues."""
    pass


class GardenManager:
    def __init__(self) -> None:
        self.plants = {}

    def add_plant(self, name: str, water: int, sun: int) -> None:
        if not name:
            raise ValueError("Plant name cannot be empty!")
        self.plants[name] = {"water": water, "sun": sun}
        print(f"Added {name} successfully")

    def water_plants(self) -> None:
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant} - success")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self, name: str) -> None:
        if name not in self.plants:
            raise ValueError(f"Plant {name} not found")

        water = self.plants[name]["water"]
        sun = self.plants[name]["sun"]

        if water > 10:
            raise ValueError(f"Water level {water} is too high (max 10)")
        if sun < 2:
            raise ValueError(f"Sunlight hours {sun} is too low (min 2)")

        print(f"{name}: healthy (water: {water}, sun: {sun})")

    def simulate_failure(self) -> None:
        raise WaterError("Not enough water in tank")


def test_garden_management() -> None:
    print("=== Garden Management System ===\n")
    manager = GardenManager()

    print("Adding plants to garden...")
    try:
        manager.add_plant("tomato", 5, 8)
    except ValueError as e:
        print(f"Error adding plant: {e}")

    try:
        manager.add_plant("lettuce", 15, 4)
    except ValueError as e:
        print(f"Error adding plant: {e}")

    try:
        manager.add_plant("", 5, 5)
    except ValueError as e:
        print(f"Error adding plant: {e}")

    print("\nWatering plants...")
    manager.water_plants()

    print("\nChecking plant health...")
    try:
        manager.check_plant_health("tomato")
    except ValueError as e:
        print(f"Error checking tomato: {e}")

    try:
        manager.check_plant_health("lettuce")
    except ValueError as e:
        print(f"Error checking lettuce: {e}")

    print("\nTesting error recovery...")
    try:
        manager.simulate_failure()
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print("System recovered and continuing...")
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
