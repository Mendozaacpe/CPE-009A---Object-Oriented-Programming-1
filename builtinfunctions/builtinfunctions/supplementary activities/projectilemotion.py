# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 07:43:50 2026

@author: Pc
"""

import math

def projectilemotion_solver(speed, angle):
    g = 9.8
    
    angle_rad = math.radians(angle)
    
    range_distance = (speed**2 * math.sin(2*angle_rad))/g
    max_height = (speed**2 * (math.sin(angle_rad))**2) / (2*g)
    
    return range_distance, max_height

