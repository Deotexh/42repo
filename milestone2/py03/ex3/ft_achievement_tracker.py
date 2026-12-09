#!/usr/bin/env python3

import random


def gen_player_achievements() -> set[str]:
    achievements: set[str] = {'Crafting Genius', 'Strategist', 'World Savior',
                              'Speed Runner', 'Survivor', 'Master Explorer',
                              'Treasure Hunter', 'Unstoppable', 'First Steps',
                              'Collector Supreme', ' Untouchable',
                              'Sharp Mind', 'Boss Slayer'}
    count: int = random.randint(0, len(achievements) // 2)
    gen: set[str] = achievements.copy()
    while (count < len(achievements)):
        gen.pop()
        count += 1
    return gen


if __name__ == "__main__":
    achievements: set[str] = {'Crafting Genius', 'Strategist', 'World Savior',
                              'Speed Runner', 'Survivor', 'Master Explorer',
                              'Treasure Hunter', 'Unstoppable', 'First Steps',
                              'Collector Supreme', ' Untouchable',
                              'Sharp Mind', 'Boss Slayer'}
    print("=== Achievement Tracker System ===")
    print("")
    alice: set[str] = gen_player_achievements()
    print(f"Player Alice: {alice}")
    bob: set[str] = gen_player_achievements()
    print(f"Player Bob: {bob}")
    charlie: set[str] = gen_player_achievements()
    print(f"Player Charlie: {charlie}")
    dylan: set[str] = gen_player_achievements()
    print(f"Player Dylan: {dylan}")
    print("")
    print(f"All distinct achievements: {achievements}")
    print("")
    print(f"Common achievements: {alice.intersection(bob, charlie, dylan)}")
    print("")
    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}")
    print("")
    print(f"Alice is missing: {achievements.difference(alice)}")
    print(f"Bob is missing: {achievements.difference(bob)}")
    print(f"Charlie is missing: {achievements.difference(charlie)}")
    print(f"Dylan is missing: {achievements.difference(dylan)}")
