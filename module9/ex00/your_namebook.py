#!/usr/bin/env python
#!/usr/bin/env python3
def array_of_names(sozluk):
    tam_isimler = []
    
    for isim, soyisim in sozluk.items():
        
        full_name = f"{isim.capitalize()} {soyisim.capitalize()}"
        
        tam_isimler.append(full_name)
        
    return tam_isimler

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))