from abc import ABC, abstractmethod
import math

#trừu tượng
class Shape(ABC):
    def __init__(self, size):
        if size <= 0:
            raise ValueError("Kich thuoc phai lon hon 0")
        #đóng gói
        self._size = size
    @property
    def size(self):
        return self._size
    @abstractmethod
    def area(self):
        pass


#Kế thừa
class Square(Shape):
    def __init__(self, side):
        super().__init__(side)
    def area(self):
        return self.size * self.size
class Circle(Shape):
    def __init__(self, radius):
        super().__init__(radius)
    def area(self):
        return math.pi * (self.size ** 2)
#đa hình
def total_area(shapes):
    return sum(shape.area() for shape in shapes)

if __name__ == "__main__":
    sq = Square(3)
    ci = Circle(2)

    print("Square(3).size =", sq.size)                  # 3
    print("Square(3).area() =", sq.area())              # 9
    print(f"Circle(2).area() = {ci.area():.2f}")        # 12.57 (chỉ làm tròn lúc in)

    drawing = [Square(3), Circle(2)]
    print(f"total_area([Square(3), Circle(2)]) = {total_area(drawing):.2f}")  # 21.57
    print("total_area([]) =", total_area([]))           # 0

    try:
        Shape(3)
    except TypeError as e:
        print("Shape(3) -> Lỗi TypeError:", e)

    for create_invalid in [lambda: Circle(0), lambda: Square(-1)]:
        try:
            create_invalid()
        except ValueError as e:
            print("Kích thước <= 0 -> Lỗi ValueError:", e)