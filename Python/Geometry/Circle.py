# Formulas:
# Area = π * r^2
# Circumference = 2 * π * r

class Circle:
    def __init__(self, radius=0.0):
        self.__radius = radius

    def set_radius(self, radius):
        self.__radius = radius

    def area(self):
        return 3.14159 * self.__radius ** 2

    def InfoCircle(self):
        return f"Circle [Radius: {self.__radius:.2f}, Area: {self.area():.2f}]"
