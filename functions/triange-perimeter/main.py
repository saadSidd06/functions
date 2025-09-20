# Python Triangle Perimeter Program by Saad Siddiqui

import math

# Intro
print("WELCOME TO THE TRIANGLE PERIMETER PROGRAM!")
print("Enter the coordinates of the vertices of a triangle...")

# Input

# Vertex A
print("\nVERTEX A")
x_coordinate_A = input("Enter x-coordinate for Vertex A: ")
x_coordinate_A = float(x_coordinate_A)
y_coordinate_A = input("Enter y-coordinate for Vertex A: ")
y_coordinate_A = float(y_coordinate_A)

# Vertex B
print("\nVERTEX B")
x_coordinate_B = input("Enter x-coordinate for Vertex B: ")
x_coordinate_B = float(x_coordinate_B)
y_coordinate_B = input("Enter y-coordinate for Vertex B: ")
y_coordinate_B = float(y_coordinate_B)

# Vertex C
print("\nVERTEX C")
x_coordinate_C = float(input("Enter x-coordinate for Vertex C: "))
y_coordinate_C = input("Enter y-coordinate for Vertex C: ")
y_coordinate_C = float(y_coordinate_C)

# HELPER FUNCTIONS

def dist(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# Output
print("\nSIDE LENGTHS & PERIMETER:")

# Side AB
AB = dist(x_coordinate_A, y_coordinate_A, x_coordinate_B, y_coordinate_B)
print("AB = " + str(AB))

# Side AC
print("AC = " + str(dist(x_coordinate_A, y_coordinate_A, x_coordinate_C, y_coordinate_C)))
AC = dist(x_coordinate_A, y_coordinate_A, x_coordinate_C, y_coordinate_C)

# Side BC
print("BC = " + str(dist(x_coordinate_B, y_coordinate_B, x_coordinate_C, y_coordinate_C)))
BC = dist(x_coordinate_B, y_coordinate_B, x_coordinate_C, y_coordinate_C)

# Process
perimeter = AB + AC + BC

print("Perimeter = " + str(perimeter))