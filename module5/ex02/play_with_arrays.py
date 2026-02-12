#!/usr/bin/env python3
original_array = [2, 8, 9, 48, 8, 22, -12, 2]
new_array_higher_than_5 = []

s = 0
while s < len(original_array):
    # Kontrol:5'ten büyük mü?
    if original_array[s] > 5:
        new_array_higher_than_5.append(original_array[s] + 2)
    s += 1

print(original_array)
print(new_array_higher_than_5)