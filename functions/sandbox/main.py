from math import *

# Momentum Formula
def momentum(m, v):
    p = m * v
    print(f"The momentum is {p} kg * m/s.")

m = float(input("What is the mass of the object? "))
v = float(input("What is the current speed of the object? "))
momentum(m, v)