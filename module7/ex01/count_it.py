#!/usr/bin/env python3
import sys
if len(sys.argv) > 1:
    parametre_sayisi = len(sys.argv) - 1
    print(f"parameters: {parametre_sayisi}")
    for p in sys.argv[1:]:
        print(f"{p}: {len(p)}")
else:
    print("none")