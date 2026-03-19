# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 08:03:00 2026

@author: Pc
"""

import math

def quadratic_solver(a, b, c):
    
    discriminant = b**2 - 4*a*c
    
    if discriminant > 0:
        root1 = (-b + math.sqrt(discriminant)) / (2*a)
        root2 = (-b - math.sqrt(discriminant)) / (2*a)
        result = f"Two real roots: {root1} and {root2}"
        
    elif discriminant == 0:
        root = -b / (2*a)
        result = f"One real root: {root}"
        
    else:
        result = "No real roots"
        
    with open ("quadratic_inputs.txt", "a") as f:
        f.write(f"a={a}, b={b}, c={c}\n")
        
    with open ("quadratic_outputs.txt", "a") as f:
        f.write(result + "\n")
        
    return result

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

print (quadratic_solver(a, b, ))