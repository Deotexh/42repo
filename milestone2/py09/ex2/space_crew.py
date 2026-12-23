from typing import Self
from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def check_mission_id(self) -> Self:
        if (not self.mission_id.startswith("M")):
            raise ValueError("Mission ID must starts with M")
        return self

    @model_validator(mode="after")
    def check_team_composition(self) -> Self:
        for person in self.crew:
            if (person.rank == Rank.COMMANDER or person.rank == Rank.CAPTAIN):
                return self
        raise ValueError("Crew needs at least 1 Commander/Captain")

    @model_validator(mode="after")
    def check_long_mission_req(self) -> Self:
        count: int = 0
        for person in self.crew:
            if (person.years_experience > 5):
                count += 1
        if (count / len(self.crew) < 0.50):
            raise ValueError("For +365 days mission, crew needs to have "
                             + "at least 50% of its member experienced "
                             + "(+5 years)")
        return self

    @model_validator(mode="after")
    def check_crew_active(self) -> Self:
        for person in self.crew:
            if (not person.is_active):
                raise ValueError("Every member of the crew has to be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    valid: SpaceMission =\
        SpaceMission(mission_name="Mars Colony Establishment",
                     mission_id="M2024_MARS",
                     destination="Mars",
                     launch_date=datetime.now(),
                     duration_days=900,
                     budget_millions=2500.0,
                     crew=[CrewMember(member_id="000",
                                      name="Sarah Connor",
                                      rank=Rank.COMMANDER,
                                      age=34,
                                      specialization="Mission Command",
                                      years_experience=7,
                                      is_active=True),
                           CrewMember(member_id="001",
                                      name="John Smith",
                                      rank=Rank.LIEUTENANT,
                                      age=49,
                                      specialization="Navigation",
                                      years_experience=6,
                                      is_active=True),
                           CrewMember(member_id="002",
                                      name="Alice Johnson",
                                      rank=Rank.OFFICER,
                                      age=23,
                                      specialization="Engineering",
                                      years_experience=2,
                                      is_active=True)])
    print("Valid mission created:")
    print(f"Mission: {valid.mission_name}")
    print(f"ID: {valid.mission_id}")
    print(f"Destination: {valid.destination}")
    print(f"Duration: {valid.duration_days} days")
    print(f"Budget: ${valid.budget_millions}M")
    print(f"Crew size: {len(valid.crew)}")
    print("Crew members:")
    for member in valid.crew:
        print(f"- {member.name} ({member.rank.name}) - ", end="")
        print(member.specialization)

    print("\n=========================================")
    print("Expected validation error:")
    try:
        invalid: SpaceMission =\
            SpaceMission(mission_name="Mars Colony Establishment",
                         mission_id="M2024_MARS",
                         destination="Mars",
                         launch_date=datetime.now(),
                         duration_days=900,
                         budget_millions=2500.0,
                         crew=[CrewMember(member_id="000",
                                          name="Harris (Le pain)",
                                          rank=Rank.COMMANDER,
                                          age=28,
                                          specialization="Mission Command",
                                          years_experience=7,
                                          is_active=True),
                               CrewMember(member_id="001",
                                          name="EnfantEnBasAge",
                                          rank=Rank.LIEUTENANT,
                                          age=2,
                                          specialization="Navigation",
                                          years_experience=6,
                                          is_active=True)])
        invalid = invalid
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
