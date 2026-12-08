#!/usr/bin/env python3

import random


if __name__ == "__main__":
    players: list[str] = ["laurent", "Gaspard", "ugo", "behzad", "Jessie",
                          "Victor", "Kim", "Quentin", "arnaud", "Valentin",
                          "kevin", "Noa", "bastien", "henri"]
    print(f"Initial list of players: {players}")
    all_cap_list: list[str] = [player.capitalize() for player in players]
    print(f"\n\nNew list with all names capitalized: {all_cap_list}")
    only_cap_list: list[str] = [player for player in players
                                if player.capitalize() == player]
    print(f"New list of capitalized names only: {only_cap_list}")
    all_score_dict: dict[str, int] = {player: random.randint(0, 424242)
                                      for player in all_cap_list}
    print(f"\nScore dict: {all_score_dict}")
    average: float = sum(all_score_dict.values()) / len(all_score_dict.items())
    print(f"\nScore average is {average:.2f}")
    high_score_dict: dict[str, int] = {
        player: score
        for (player, score) in all_score_dict.items()
        if score > average
    }
    print(f"\nHigh scores: {high_score_dict}")
