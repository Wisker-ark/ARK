"""Задача 2"""
class Point:
    def __init__(self, x: float, y: float):
        self.coords = (x, y)

    def get_x(self) -> float:
        return self.coords[0]

    def get_y(self) -> float:
        return self.coords[1]

    def move(self, dx: float, dy: float) -> None:
        pass

p = Point(2.0, 3.0)
print(p.get_x())
print(p.get_y())
p.move(1.0, -0.5)
print(p.coords)