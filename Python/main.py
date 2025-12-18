from clothers.Shirt import Color,Size,Shirt
from Geometry.Earth import Earth
from Geometry.Circle import Circle
from Geometry.Rectangle import Rectangle
from Geometry.Cylinder import Cylinder
s1 = Shirt()  
s1.set_color(Color.BLACK)
s2 = Shirt(Color.BLACK , Size.M , price = 500.0)
s1.Info()
s2.Info()
print("==================================")

print("---EARTH---")
print("G : ",Earth.G)
print("RADIUS : ",Earth.RADIUS)
print("MASS : ",Earth.MASS)
print("==================================")

print("---CIRCLE---")
c = Circle()
c.set_radius(8.0)
print(c.InfoCircle())

print("---RECTANGLE---")
r = Rectangle()
r.set_width(7.0)
r.set_height(8.0)
print(r.InfoRectangle())

print("---CYLINDER---")
cy = Cylinder()
cy.set_radius(4.0)
cy.set_height(5.0)
print(cy.InfoCylinder())
