class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def __str__(self):
        return f"Прямоугольник: длина={self.length}, ширина={self.width}"

    def area(self):
        """Вычисляет площадь прямоугольника"""
        return self.length * self.width

    def perimeter(self):
        """Вычисляет периметр прямоугольника"""
        return 2 * (self.length + self.width)