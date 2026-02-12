#!/usr/bin/env python3
import sys

parametre_sayisi = len(sys.argv) - 1
if parametre_sayisi > 0:
    print(sys.argv[1])
else:

#if parametre_sayisi == 0:
    print("None")