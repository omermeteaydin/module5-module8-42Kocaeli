#!/usr/bin/env python3
import sys
# Listeden 1 çıkarıyoruz çünkü ilk eleman (index 0) dosyanın adıdır parametre değildir.
parametre_sayisi = len(sys.argv) - 1

# Sonucu istenen formatta yazdırıyoruz.
print(f"Number of parameters: {parametre_sayisi}.")


