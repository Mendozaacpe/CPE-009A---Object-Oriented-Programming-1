# -*- coding: utf-8 -*-
"""
Created on Wed Mar 18 15:31:33 2026

@author: TIPQC
"""

def generate_truthtable(number_of_variable = 0):
    if number_of_variables == 0:
        return "You need to enter an integer"
    else:
        total_combinations = 2**number_of_variables
        combinations_list = []
        for i in rannge(total_combinations):
            bin_equivalent = bin(i)[2:]
            while len(bibn_equivalent) <number_of_variables:
                bin_equivalent = "0" +bin_equivalent
            combinations_list.append(tuple(int(val) for val in bin_equivalent))
        return combinations_list
    
def evaluate_propositional_logic():
    evaluate_propositional_logic(generate_truthtable(3))
    