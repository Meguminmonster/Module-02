def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    try:
        for plant in plant_list:
            if plant is None:
                raise ValueError("Cannot water None - invalid plant!")
            print(f"Watering {plant}...")
        print("Watering completed successfully!")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")

    print("Testing normal watering...")
    try:
        water_plants(["tomato", "lettuce", "carrots"])
    except ValueError as e:
        print(f"Error: {e}")

    print("\nTesting with error...")
    try:
        water_plants(["tomato", None])
    except ValueError as e:
        print(f"Error: {e}")

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
