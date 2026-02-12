#!/usr/bin/env python3
import sys

if len(sys.argv) == 2:
    metin = sys.argv[1]
    sonuc = ""

    for harf in metin:
        if harf == 'z':
            sonuc += "z"

    if sonuc != "":
        print(sonuc)
    else:
        print("none")
else:
    print("none")