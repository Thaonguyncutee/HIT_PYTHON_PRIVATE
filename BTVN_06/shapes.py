
from abc import ABC, abstractmethod
import math
#trừu tượng
class Shape(ABC):
    def __init__(self, size):
        if size <= 0:
            raise ValueError("Kich thuoc lon hon 0")
        #đóng gói
        self._size = size

    @property
    def size(self):
        return self._size

    @abstractmethod
    def area(self):
        pass
#kế thừa
class Square(Shape):
    def __init__(self, side):
        super().__init__(side)

    def area(self):
        return self._size * self._size

class Circle(Shape):
    def __init__(self, radius):
        super().__init__(radius)

    def area(self):
        return math.pi * self._size ** 2
#đa hình
def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.area()
    return total


a = Square(3)
b = Circle(2)

print("Dien tich hinh vuong:", a.area())
print("Dien tich hinh tron:", round(b.area(), 2))

print("Tong dien tich:", round(total_area([a, b]), 2))
print("Danh sach rong:", total_area([]))