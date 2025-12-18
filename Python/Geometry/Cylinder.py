import math

# Formulas:
# Volume = π * r^2 * h
# Surface Area = 2πrh + 2πr^2

class Cylinder:
    def __init__(self, radius=1.0, height=1.0):
        self.__radius = radius
        self.__height = height

    def set_radius(self, radius):
        self.__radius = radius

    def set_height(self, height):
        self.__height = height

    def area(self):
        return 2 * math.pi * self.__radius * (self.__radius + self.__height)

    def volume(self):
        return math.pi * self.__radius ** 2 * self.__height

    def InfoCylinder(self):
        return (
            f"Cylinder [Radius: {self.__radius:.2f}, "
            f"Height: {self.__height:.2f}, "
            f"Area: {self.area():.2f}, "
            f"Volume: {self.volume():.2f}]"
        )
