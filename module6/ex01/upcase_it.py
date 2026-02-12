#!/usr/bin/env python3
import sys
parametre_sayisi = len(sys.argv) - 1
while parametre_sayisi == 1:
    print(sys.argv[1].upper())
    break
else:
    print("None")