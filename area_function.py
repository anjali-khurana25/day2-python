'''
2) write a program in python to find the surface area and volume of cube, cylinder, cone and cuboid.
'''

def cube(side):
    surface_area = 6 * (side ** 2)
    volume = side ** 3
    return surface_area, volume
def cylinder(radius, height):
    surface_area = 2 * 3.14 * radius * (radius + height)
    volume = 3.14 * (radius ** 2) * height
    return surface_area, volume
def cone(radius, height):
    surface_area = 3.14 * radius * (radius + (height ** 2 + radius ** 2) ** 0.5)
    volume = (1/3) * 3.14 * (radius ** 2) * height
    return surface_area, volume
def cuboid(length, width, height):
    surface_area = 2 * (length * width + length * height + width * height)
    volume = length * width * height
    return surface_area, volume

cube_sa, cube_vol = cube(5) 
cylinder_sa, cylinder_vol = cylinder(3, 7)
cone_sa, cone_vol = cone(4, 9)
cuboid_sa, cuboid_vol = cuboid(2, 3, 4)
print(f"Cube: Surface Area = {cube_sa}, Volume = {cube_vol}")
print(f"Cylinder: Surface Area = {cylinder_sa}, Volume = {cylinder_vol}")
print(f"Cone: Surface Area = {cone_sa}, Volume = {cone_vol}")
print(f"Cuboid: Surface Area = {cuboid_sa}, Volume = {cuboid_vol}")