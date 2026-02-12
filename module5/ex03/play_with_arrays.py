#!/usr/bin/env python3
original_array = [2, 8, 9, 48, 8, 22, -12, 2]
new_set = set() # Boş bir küme

for x in original_array:
    if x > 5:
        new_set.add(x + 2) # Listelerdeki .append() yerine setlerde .add() kullanılır

print(original_array)
print(new_set)