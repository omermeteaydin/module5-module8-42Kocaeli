#!/usr/bin/env python3
original_array=[2, 8, 9, 48, 8, 22, -12, 2]
new_array=[]
s=0
while s < len(original_array):
    new_array.append(original_array[s] + 2)
    s+=1
print(new_array)