from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0, le=100)
    oxygen_level: float = Field(..., ge=0, le=100)
    last_maintenance: datetime | None = None
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    valid: SpaceStation = SpaceStation(station_id="ISS001",
                                       name="International Space Station",
                                       crew_size=6,
                                       power_level=85.5,
                                       oxygen_level=92.3)
    print("Valid station created:")
    print(f"ID: {valid.station_id}")
    print(f"Name: {valid.name}")
    print(f"Crew: {valid.crew_size} people")
    print(f"Power: {round(valid.power_level, 1)}%")
    print(f"Oxygen: {round(valid.oxygen_level, 1)}%")
    print(f"Status: {"Operational"
                     if valid.is_operational
                     else "Unoperational"}")
    print("\n========================================")
    print("Expected validation error:")
    try:
        invalid: SpaceStation =\
                SpaceStation(station_id="BRUH001",
                             name="Broken Rotten Unusable House",
                             crew_size=21,
                             power_level=85.5,
                             oxygen_level=92.3)
        invalid = invalid
    except ValidationError as e:
        print(e.errors()[0].get("msg"))


if __name__ == "__main__":
    main()
