#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, days_old: int,
                 height: float, spd_grow: float) -> None:
        if (days_old < 0):
            print(f"{name}: Error, age can't be negative")
            self.days_old = 0.0
        else:
            self.days_old = days_old
        if (height < 0):
            print(f"{name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height

        self.name = name
        self._speed_grow = spd_grow

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self.days_old} days old")
        return

    def grow(self) -> None:
        self._height += self._speed_grow
        return

    def age(self) -> None:
        self._days_old += 1
        return

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        else:
            self._days_old = new_age
            print(f"Age update: {self._days_old} days")
        return

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        else:
            self._height = new_height
            print(f"Height update: {self._height:.1f}cm")
        return

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_old


class Flower(Plant):
    def __init__(self, name: str, days_old: int, height: float,
                 spd_grow: float, color: str) -> None:
        super().__init__(name, days_old, height, spd_grow)
        self.color = color
        self.blooming = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if (self.blooming):
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")

    def bloom(self) -> None:
        self.blooming = True


class Tree(Plant):
    def __init__(self, name: str, days_old: int, height: float,
                 spd_grow: float, trunk_diameter: float):
        super().__init__(name, days_old, height, spd_grow)
        self.diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.diameter}cm")

    def produce_shade(self):
        print(f"Tree {self.name} now produces a shade of ", end="")
        print(f"{self._height}cm long and {self.diameter}cm wide.")
