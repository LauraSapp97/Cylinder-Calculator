"""
Program: CylinderCalculator.py
Last Update: 9/12/2025
Author: Laura McGinn
The purpose of this program is to calculate the surface area and volume of a cylinder based on user inputs.
"""
#imports
import math

#declare variables
radius = 0
height = 0
surface_area = float
volume = float

#ask for user input
radius = float(input("Please enter the radius of the cylinder: "))
height = float(input("Please enter the height of the cylinder: "))

#run calculations
surface_area = (((2 * math.pi) * radius) * height) + (2 * math.pi) * (radius ** 2)
volume = (math.pi * (radius ** 2)) * height

#display answers
print("Surface area of the cylinder is", f"{surface_area:.2f}", "square units.")
print("Volume of the cylinder is", f"{volume:.2f}", "cubic units.")