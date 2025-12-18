import math

# ----- EARTH -----
class Earth:
    G = 9.8
    RADIUS = 6.3781E6
    MASS = 5.97E24


# ----- CIRCLE -----
class Circle:
    def __init__(self, radius=0.0):
        self.__radius = radius

    def get_radius(self):
        return self.__radius

    def set_radius(self, radius):
        self.__radius = radius

    def area(self):
        return math.pi * self.__radius ** 2

    def diameter(self):
        return 2 * self.__radius

    def circumference(self):
        return 2 * math.pi * self.__radius

    def info_circle(self):
        print(
            f"Circle [Radius: {self.__radius}, "
            f"Area: {self.area():.2f}, "
            f"Diameter: {self.diameter():.2f}, "
            f"Circumference: {self.circumference():.2f}]"
        )


# ----- CYLINDER -----
class Cylinder:
    def __init__(self, radius=0.0, height=0.0):
        self.__radius = radius
        self.__height = height

    def area(self):
        return 2 * math.pi * self.__radius**2 + 2 * math.pi * self.__radius * self.__height

    def volume(self):
        return math.pi * self.__radius**2 * self.__height

    def info_cylinder(self):
        print(
            f"Cylinder [Radius: {self.__radius}, Height: {self.__height}, "
            f"Surface Area: {self.area():.2f}, Volume: {self.volume():.2f}]"
        )


# ----- RECTANGLE -----
class Rectangle:
    def __init__(self, width=0.0, height=0.0):
        self.__width = width
        self.__height = height

    def area(self):
        return self.__width * self.__height

    def info_rectangle(self):
        print(
            f"Rectangle [Width: {self.__width}, Height: {self.__height}, "
            f"Area: {self.area():.2f}]"
        )


# ----- MAIN -----
if __name__ == "__main__":
    print("--- Earth ---")
    print(f"G: {Earth.G}")
    print(f"Radius: {Earth.RADIUS}")
    print(f"Mass : {Earth.MASS}")

    print("\n--- Objects ---")
    c = Circle(5.0)
    c.info_circle()

    r = Rectangle(4.0, 6.0)
    r.info_rectangle()

    cy = Cylinder(3.0, 10.0)
    cy.info_cylinder()
