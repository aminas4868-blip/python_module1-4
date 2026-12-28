#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, days_old: int,
                 height: float, spd_grow: float) -> None:
        self.days_old = days_old
        self.name = name
        self.height = height
        self.speed_grow = spd_grow

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days_old} days old")
        return

    def grow(self) -> None:
        self.height += self.speed_grow
        return

    def age(self) -> None:
        self.days_old += 1
        return


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30, 0.5)
    oak = Plant("Oak", 365, 200, 0.8)
    cactus = Plant("Cactus", 90, 5, 0.4)
    sunflower = Plant("Sunflower", 45, 80, 0.2)
    fern = Plant("Fern", 120, 15, 0.4)
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    rose.show()
    print("Created: ", end="")
    oak.show()
    print("Created: ", end="")
    cactus.show()
    print("Created: ", end="")
    sunflower.show()
    print("Created: ", end="")
    fern.show()
