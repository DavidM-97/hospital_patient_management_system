def prijavljivanjelekara():
    for i in range(3):
        listalekara = open("lekarizalogin.txt", "r")  # otvaramo  fajl i upisujemo ga u listalekara
        print("Unesite korisnicko ime i lozinku da se prijavite")
        user = str(input("Korisnicko ime:"))
        passw = str(input("Korisnicka lozinka:"))
        for oclistlek in listalekara:  # otvorenu listu ocitavamo u oclistelek
                podeljena = oclistlek.split("|")  # svaki red fajla delim po usravn orijentisanoj crti
                drdeo = podeljena[1:2]  # definisanje drugog dela liste koji nam je potreban
                for j in drdeo:
                    korime = j.strip().split(":")[0]
                    sifra = j.strip().split(":")[1]
                    if user == korime and passw == sifra:
                        print("Uspesno ste se prijavili kao: ", korime)
                        return korime
                    else:
                        korime=0
    return korime
    listalekara.close()
