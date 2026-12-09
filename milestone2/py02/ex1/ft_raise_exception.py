#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temp_int: int = int(temp_str)
    if (temp_int < 0):
        raise ValueError(temp_str + " is too cold for this plant " +
                         "you ain't that cold little bro")
    elif (temp_int > 40):
        raise ValueError(temp_str + " is TOO HOT!!! Do you want a garden " +
                         "or a damn hamam???")
    return int(temp_str)


def test_temperature() -> None:
    try_value: str = "25"
    print(f"Input is '{try_value}'")
    tmp: int = input_temperature(try_value)
    print(f"Temperature is now {tmp}°CELSIUS and not FARAHNHEIGHT")
    print("CELSIUS!!!")

    try_value = "abc"
    print(f"\nInput is '{try_value}'")
    try:
        tmp = input_temperature(try_value)
    except ValueError:
        print(f"Caught input_temperature error: '{try_value}' is made", end='')
        print(" of letters there's not even a single digit???? Bro????")

    try_value = "100"
    print(f"\nInput is '{try_value}'")
    try:
        tmp = input_temperature(try_value)
    except ValueError as e:
        print(f"{e}")

    try_value = "-50"
    print(f"\nInput is '{try_value}'")
    try:
        tmp = input_temperature(try_value)
    except ValueError as e:
        print(f"{e}")

    print("\nTenjō tenge, yuiga dokuson")
    print("(Throughout heaven and earth, I alone am the honored one)")


if __name__ == "__main__":
    test_temperature()
