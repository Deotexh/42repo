#!/usr/bin/env python3

class GardenError(Exception):

    def __init__(self, message: str = "Unknown garden error"):
        self.message = message
        super().__init__(self.message)


class PlantError(GardenError):

    def __init__(self, message: str = "Unknown plant error"):
        self.message = message
        super().__init__(self.message)


class WaterError(GardenError):

    def __init__(self, message: str = "Unknown water error"):
        self.message = message
        super().__init__(self.message)


def water_plant(plant_name: str) -> None:
    if (plant_name != plant_name.capitalize()):
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name.capitalize()}: [OK]!")


def test_watering_system() -> None:
    print("Opening watering system")
    try:
        water_plant("Tomato")
        water_plant("Potato")
        water_plant("gojo")
        water_plant("Welcometo42to")
        water_plant("mybraincell")
    except PlantError as e:
        print(f"Caught a PlantError: {e}")
        print(".. ending tests, I'm leaving.")
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Testing watering plants... ==")
    test_watering_system()
    print("\nBla, bla, bla, cleaned up everyting...")
    print("See, I'm doing fine no need to stress bro oOOOOOHH", end='')
    print("WATCH OUT A💥N 💥💥💥AIRSTRIKE 💥")
