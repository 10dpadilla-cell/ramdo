#!/usr/bin/env python3
"""A simple text-based adventure inspired by Oregon Trail but themed around slaying cyclops.
"""

import random
import sys

class Game:
    def __init__(self):
        self.health = 100
        self.supplies = 50
        self.distance = 0
        self.monsters_defeated = 0
        self.weapon_damage = 5  # base damage without crafted weapon

    def status(self):
        print(f"\nHealth: {self.health}, Supplies: {self.supplies}, Distance: {self.distance} miles")

    def encounter(self):
        # Random event
        roll = random.randint(1, 6)
        if roll <= 3:
            self.supplies -= random.randint(5, 15)
            print("You foraged for food but lost some supplies.")
        elif roll <= 5:
            print("A cyclops ambushed you!")
            while True:
                choice = input("Do you fight (f) or run (r)? ").strip().lower()
                if choice == 'f':
                    self.fight_cyclops()
                    break
                elif choice == 'r':
                    self.health -= random.randint(5, 20)
                    print("You flee and suffer some wounds.")
                    break
                else:
                    print("Invalid choice")
        else:
            print("You spotted a cyclops!")
            self.fight_cyclops()

    def fight_cyclops(self):
        cyclops_health = 50
        while cyclops_health > 0 and self.health > 0:
            action = input("Do you fight (f) or flee (r)? ").strip().lower()
            if action == 'f':
                damage = random.randint(10, 25)
                cyclops_health -= damage
                print(f"You strike the cyclops for {damage} damage!")
                if cyclops_health <= 0:
                    print("You have slain the cyclops!")
                    self.monsters_defeated += 1
                    break
                self.health -= random.randint(5, 15)
                print("The cyclops hits back!")
            elif action == 'r':
                self.health -= random.randint(5, 15)
                print("You flee but the cyclops wounds you in the process.")
                break
            else:
                print("Invalid choice")

    def travel(self):
        miles = random.randint(5, 20)
        self.distance += miles
        print(f"You travel {miles} miles.")
        self.supplies -= random.randint(1, 5)
        self.encounter()

    def forage(self):
        # attempt to find supplies or trigger an encounter
        print("You spend some time foraging...")
        roll = random.randint(1, 6)
        if roll <= 3:
            found = random.choice([15, 20, 50])
            self.supplies += found
            print(f"You found {found} supplies!")
        elif roll == 4 or roll == 5:
            print("A hidden cyclops ambushes you while foraging!")
            # give player choice to fight or run
            while True:
                choice = input("Do you fight (f) or run (r)? ").strip().lower()
                if choice == 'f':
                    # simple fight sequence
                    damage = random.randint(10, 25)
                    self.health -= random.randint(5, 15)
                    print(f"You battle the cyclops for {damage} damage and take some hits.")
                    if self.health <= 0:
                        print("The cyclops overpowers you.")
                    else:
                        print("You managed to escape the fight!")
                    break
                elif choice == 'r':
                    self.health -= random.randint(5, 15)
                    print("You run away but the cyclops injures you as you flee.")
                    break
                else:
                    print("Invalid choice")
        else:
            print("The area seems barren. You find nothing.")

    def craft(self):
        # simple crafting to trade supplies for health or gear
        if self.supplies < 10:
            print("Not enough supplies to craft anything.")
            return
        print("""Crafting options:
1) Health potion (10 supplies -> +20 health)
2) Wooden sword (15 supplies -> weapon damage 2)
3) Stone sword (20 supplies -> weapon damage 25)
4) Iron sword (67 supplies -> weapon damage 40)""")
        choice = input("Choose 1-4: ").strip()
        if choice == '1':
            if self.supplies < 10:
                print("Not enough supplies for a potion.")
            else:
                self.supplies -= 10
                self.health = min(100, self.health + 20)
                print("You brew a potion and regain health.")
        elif choice == '2':
            if self.supplies < 15:
                print("Not enough supplies for a wooden sword.")
            else:
                self.supplies -= 15
                self.weapon_damage = 2
                print("You craft a wooden sword (damage 2).")
        elif choice == '3':
            if self.supplies < 20:
                print("Not enough supplies for a stone sword.")
            else:
                self.supplies -= 20
                self.weapon_damage = 25
                print("You craft a stone sword (damage 25).")
        elif choice == '4':
            if self.supplies < 67:
                print("Not enough supplies for an iron sword.")
            else:
                self.supplies -= 67
                self.weapon_damage = 40
                print("You craft an iron sword (damage 40).")
        else:
            print("Invalid crafting choice.")

    def check_game_over(self):
        if self.health <= 0:
            print("You have died on your journey.")
            return True
        if self.supplies <= 0:
            print("You've run out of supplies and cannot continue.")
            return True
        return False

    def play(self):
        print("Welcome to Cyclops Trail!")
        while True:
            self.status()
            choice = input("Do you want to travel (t), rest (r), forage (f) or craft (c)? ").strip().lower()
            if choice == 't':
                self.travel()
            elif choice == 'r':
                self.health = min(100, self.health + random.randint(5, 15))
                print("You rest and regain some health.")
            elif choice == 'f':
                self.forage()
            elif choice == 'c':
                self.craft()
            else:
                print("Invalid option.")
            if self.check_game_over():
                break
        print(f"Game over. Distance traveled: {self.distance} miles, cyclops slain: {self.monsters_defeated}")


if __name__ == '__main__':
    game = Game()
    game.play()
