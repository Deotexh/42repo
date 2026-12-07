#!/usr/bin/env python3

import sys

if __name__ == "__main__":
    inventory: dict[str, int] = dict()
    for arg in sys.argv:
        if (arg == sys.argv[0]):
            continue
        try:
            if (arg.count(":") != 1):
                raise SyntaxError(f"Error - invalid parameter {arg}")
            arg_split: list[str] = arg.split(":")
            key: str = arg_split[0]
            value: int = int(arg_split[1])
            if (key in inventory):
                print(f"Redundant item {key} - discarding")
                continue
            elif (value < 1):
                raise ValueError(" can't have less than one item")
        except ValueError as e:
            print(f"Quantity error for {key}: ", end='')
            if (e):
                print(f"{e}")
            else:
                print(f"invalid literal for int() with base 10: {
                      arg_split[1]}")
        except SyntaxError as e:
            print(f"{e}")
        else:
            inventory.update({key: value})
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    if (len(inventory) > 0):
        total: int = sum(inventory.values())
        print(f"Total quantity of the {len(inventory.keys())} items: {total}")

        least_quant: str = ""
        min_cmp_quant: int = 0

        most_quant: str = ""
        max_cmp_quant: int = 0
        for key, value in inventory.items():
            if (min_cmp_quant == 0):
                min_cmp_quant = value
                least_quant = key
            elif (value < min_cmp_quant):
                min_cmp_quant = value
                least_quant = key
            if (value > max_cmp_quant):
                max_cmp_quant = value
                most_quant = key
            print(f"Item {key} represents {round(value / total * 100, 1)}%")

        print(f"Item most abundant: {most_quant} with quantity {max_cmp_quant}")
        print(f"Item least abundant: {least_quant} with quantity {min_cmp_quant}")

        inventory.update({"tears": 999999999})
        print(f"Updated inventory: {inventory}")
