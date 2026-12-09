#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    try_value: str = "25"
    print(f"Input is '{try_value}'")
    tmp: int = input_temperature(try_value)
    print(f"Temperature is now {tmp}°CELSIUS and not FARAHNHEIGHT")
    print("CELSIUS!!!\n")

    try_value = "abc"
    print(f"Input is '{try_value}'")
    try:
        tmp = input_temperature(try_value)
    except ValueError:
        print(f"Caught input_temperature error: '{try_value}' is made", end='')
        print(" of letters there's not even a single digit????")

    print("LOOK")
    print("I'M STILL STAANNDING")
    print("'fin j'crois")
    print("Nan ptn je crois que je me sens partir")
    print("Aled...")
    print("\n\n\n\n\nSike...")


if __name__ == "__main__":
    test_temperature()
