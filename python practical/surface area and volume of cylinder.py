import math

radius = float(input("Enter the radius of the cylinder: "))
height = float(input("Enter the height of the cylinder: "))

volume = math.pi * radius**2 * height
surface_area = 2 * math.pi * radius * (radius + height)

print("Volume of the cylinder:", volume)
print("Surface area of the cylinder:", surface_area)
