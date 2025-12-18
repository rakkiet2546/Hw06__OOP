import math

# Formula:
# Area = width * height

class Rectangle:
    def __init__(self, width=0.0, height=0.0):
        self.__width = width
        self.__height = height

    def set_width(self, width):
        self.__width = width

    def set_height(self, height):
        self.__height = height

    def area(self):
        return self.__width * self.__height

    def InfoRectangle(self):
        return f"Rectangle [Width: {self.__width:.2f}, Height: {self.__height:.2f}, Area: {self.area():.2f}]"
