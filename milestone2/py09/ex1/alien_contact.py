from enum import Enum
from typing import Self
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime = datetime.now()
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: None | str = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def check_id(self) -> Self:
        if (not self.contact_id.startswith("AC")):
            raise ValueError(f"{self.contact_id}: "
                             + "Contact does not start with 'AC'")
        return self

    @model_validator(mode="after")
    def check_phys_report(self) -> Self:
        if (self.contact_type is ContactType.PHYSICAL
                and not self.is_verified):
            raise ValueError(f"{self.contact_id}: "
                             + "Is a physical contact report "
                             + "and hence needs be to verified")
        return self

    @model_validator(mode="after")
    def check_tele_report(self) -> Self:
        if (self.contact_type is ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError(f"{self.contact_id}: "
                             + "Is a telepathic contact report "
                             + "and hence needs at least 3 witnesses")
        return self

    @model_validator(mode="after")
    def check_strong_signal(self) -> Self:
        if (self.signal_strength > 7 and (self.message_received is None
                                          or self.message_received == "")):
            raise ValueError(f"{self.contact_id}: "
                             + "Signal is stronger than 7 and thus contact "
                             + "should have a message received")
        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    valid: AlienContact =\
        AlienContact(contact_id="AC_2024_001",
                     contact_type=ContactType.RADIO,
                     location="Area 51, Nevada",
                     signal_strength=8.5,
                     duration_minutes=45,
                     witness_count=5,
                     message_received='Greetings from Zeta Reticuli')

    print("Valid contact report:")
    print(f"ID: {valid.contact_id}")
    print(f"Type: {valid.contact_type}")
    print(f"Location: {valid.location}")
    print(f"Signal: {valid.signal_strength}/10")
    print(f"Duration: {valid.duration_minutes}")
    print(f"Witnesses: {valid.witness_count}")
    print(f"Message: {valid.message_received}")
    print("\n======================================")
    print("Expected validation error:")
    try:
        invalid: AlienContact =\
            AlienContact(contact_id="AC_2024_002",
                         contact_type=ContactType.TELEPATHIC,
                         location="My bedroom, MyHouse.wad",
                         signal_strength=3,
                         duration_minutes=45,
                         witness_count=1)
        invalid = invalid
    except ValidationError as e:
        print(e.errors()[0]["ctx"]["error"])


if __name__ == "__main__":
    main()
