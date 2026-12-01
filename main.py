from graphics import rectangle, circle

print("RECTANGLE")
print("Area:", rectangle.area(10, 5))
print("Perimeter:", rectangle.perimeter(10, 5))

print("CIRCLE")
print("Area:", circle.area(7))
print("Perimeter:", circle.perimeter(7))

from graphics.threedgraphics.cuboid import area, volume



print("\nCUBOID")
print("Area:", area(5, 4, 3))
print("Volume:", volume(5, 4, 3))



from graphics.threedgraphics import sphere

print("\nSPHERE")
print("Area:", sphere.area(7))
print("Perimeter:", sphere.perimeter(7))

