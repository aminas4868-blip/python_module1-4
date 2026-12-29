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


if __name__ == "__main__":
    rose = Plant("Rose", 10, 15.0, 0.8)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    rose.show()
    print(" ")
    rose.set_height(25)
    rose.set_age(30)
    print(" ")
    rose.set_height(-2)
    rose.set_height(-2)
    print(" ")
    print("Current state: ", end="")
    rose.show()
