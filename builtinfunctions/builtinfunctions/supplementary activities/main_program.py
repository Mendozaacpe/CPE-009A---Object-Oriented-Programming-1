# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 07:48:24 2026

@author: Pc
"""

from projectilemotion import projectilemotion_solver

speed = 11.0
angle = 20.0

range_distance, max_height = projectilemotion_solver(speed, angle)

print ("Horizontal Distance:", range_distance, "meters")
print ("Maximum Height:", max_height, "meters")
