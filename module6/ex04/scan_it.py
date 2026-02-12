#!/usr/bin/env python3
import sys
import re # Modülü ekliyoruz
parametre_sayisi = len(sys.argv) - 1


if parametre_sayisi == 2:
    keyword = sys.argv[1]
    text = sys.argv[2]
    
    # re.findall() kelimeyi her bulduğunda listeye ekler
    # Örneğin ["the", "the"] gibi bir liste döner
    matches = re.findall(keyword, text)
    
    # Listenin uzunluğu bize kaç tane bulunduğunu verir
    count = len(matches)
    
    if count > 0:
        print(count)
    else:
        print("none")
else:
    print("none")