#!/usr/bin/env python3
import sys
if len(sys.argv) == 3:
    sayi1 = int(sys.argv[1])
    sayi2 = int(sys.argv[2])

    if sayi1 < sayi2:
       
        #range son dahil degil
        liste = list(range(sayi1, sayi2 + 1))
        print(liste)
    else:
        print("none")
else:
    print("none")