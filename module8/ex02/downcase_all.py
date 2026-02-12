#!/usr/bin/env python3
import sys

def downcase_it(metin):
    return metin.lower()

if len(sys.argv) == 1:
    print("none")
else:
    for parametre in sys.argv[1:]:
        kucuk_hali = downcase_it(parametre)
        print(kucuk_hali)