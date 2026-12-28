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
