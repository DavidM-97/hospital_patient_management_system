def dodavanjelekara():
    fajl = open("lekarizalogin.txt", "a")
    ime = input("Unesite ime lekara: ")
    prezime = input("Unesite prezime lekara: ")
    username = input("Unesite korisnicko ime lekara: ")
    lozinka = input("Unesite lozinku lekara: ")
    fajl.write(ime + ":" + prezime + "|" + username + ":" + lozinka + "\n")
    fajl.close()