#!/usr/bin/env python3
import sys
if len(sys.argv) == 2:
   
    dogru_kelime = sys.argv[1]
    kullanici_cevabi = input("What was the parameter? ")
    
    if kullanici_cevabi == dogru_kelime:
        print("Good job!")
    else:
        print("Nope, sorry...")
else:
    print("none")