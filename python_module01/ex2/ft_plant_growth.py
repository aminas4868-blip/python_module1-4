#!/usr/bin/env python3
class Plant:
    days_old: int
    name: str
    height: float
    speed_grow: float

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
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.days_old = 30
    rose.speed_grow = 0.8
    print("=== Garden Plant Growth ===")
    day = 1
    rose.show()
    while (day <= 7):
        print(f"=== day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
        day += 1
