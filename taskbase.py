import Rectangle

# Демонстрация работы класса
if __name__ == "__main__":
    # Создаем прямоугольники
    rect1 = Rectangle.Rectangle(5, 3)
    rect2 = Rectangle.Rectangle(7, 2)
    rect3 = Rectangle.Rectangle(4, 4)

    # Тестируем методы
    print(rect1)
    print(f"Площадь: {rect1.area()}")
    print(f"Периметр: {rect1.perimeter()}")
    print()

    print(rect2)
    print(f"Площадь: {rect2.area()}")
    print(f"Периметр: {rect2.perimeter()}")
    print()

    print(rect3)
    print(f"Площадь: {rect3.area()}")
    print(f"Периметр: {rect3.perimeter()}")