# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 07:36:24 2026

@author: Pc
"""

def word_filter(sentence, bad_words):
    words = sentence.split()
    
    for i in range (len(words)):
        good_words = words[i].lower()
        
        if good_words in bad_words:
            words[i] = "*" * len(words[i])
            
    filtered_sentence = " ".join(words)
    return filtered_sentence

#EXAMPLE
sentence = "We're so dumb and crazy"
bad_words = ["dumb" , "crazy"]

print (word_filter(sentence, bad_words))