#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, days_old: int,
                 height: float, spd_grow: float) -> None:
        if (days_old < 0):
            print(f"{name}: Error, age can't be negative")
            self._days_old = 0
        else:
            self._days_old = days_old
        if (height < 0):
            print(f"{name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height

        self.name = name
        self._speed_grow = spd_grow

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._days_old} days old")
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


class Vegetable(Plant):
    def __init__(self, name: str, days_old: int, height: float,
                 spd_grow: float, harvest_seaso: str):
        super().__init__(name, days_old, height, spd_grow)
        self.seaso = harvest_seaso
        self.nutri = 0

    def show(self):
        super().show()
        print(f"Harvest season: {self.seaso}")
        print(f"Nutritional value: {self.nutri}")

    def grow(self):
        super().grow()
        self.nutri += 1


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 10, 15.0, 0.8, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 365, 200.0, 1.0, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 10, 5.0, 2.1, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()