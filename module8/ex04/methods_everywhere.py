#!/usr/bin/env python3
import sys
def shrink(metin):
    print(metin[:8])

def enlarge(metin):
    eksik_sayisi = 8 - len(metin)
    print(metin + ('Z' * eksik_sayisi))

if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        uzunluk = len(arg)
        
        if uzunluk > 8:
            shrink(arg)
        elif uzunluk < 8:
            enlarge(arg)
        else:
            print(arg)
else:
    print("none")