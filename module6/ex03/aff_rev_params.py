#!/usr/bin/env python3
import sys
parametre_sayisi = len(sys.argv) - 1

if parametre_sayisi < 2:
    print("None")
else:
    parametre = sys.argv[1:]
    parametre.reverse()
    for p in parametre:
        print(p)