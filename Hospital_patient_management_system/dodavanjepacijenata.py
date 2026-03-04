def prijavapacijenata():
    fajl = open("pacijenti.txt", "a")
    print("Prijavljivanje kod lekara. \n Unesite svoje podatke.")
    imepacijenta = str(input("Unesite ime:"))
    prezimepacijenta = str(input("Unesite prezime:"))
    jmbg = int(input("Unesite JMBG:"))
    mesec = int(input("Unesi mesec:"))
    dan = int(input("Unesite dan:"))
    godina = int(input("Unesite godinu:"))
    while mesec <= 0 or mesec >= 13:
        mesec = int(input("Unesite redni broj meseca od 1-12"))
    if mesec == 2:
        while dan <= 0 or dan > 29:
            dan = int(input("Unesite datum rodjenja u mesecu februaru max 29"))
    elif mesec == 1 or mesec == 3 or mesec == 5 or mesec == 7 or mesec == 8 or mesec == 10 or mesec == 12:
        while dan <= 0 or dan > 31:
            dan = int(input("Unesite datum rodjenja u mesecu koji ima maksimalno 31 dan"))
    else:
        while dan <= 0 or dan > 30:
            dan = int(input("Unesite datum rodjenja u mesecu koji ima maksimalno 30 dana"))
    while godina < (1900):
        godina = int(input("Unesite vazecu godinu rodjenja, vecu od 1900"))
    bolest = str(input("Na sta se zalite, sta je problem:"))
    ekg = str(input("Ukoliko imate ekg signal unesite njegov naziv .txt, u suprotnom unesite 'nema':"))
    fajl.write(
        imepacijenta + "|" + prezimepacijenta + "|" + str(jmbg) + "|" + str(dan) + "," + str(mesec) + "," + str(
            godina) + "|" + bolest + "|" + ekg + "\n")
    if ekg != "nema":
        novisignal = open(ekg, "w")
        print("  Pravljenje EKG signala,"
              "         \nVrednst signala se unosi za svaki vremenski interval od 0.001 sekund"
              "         \nUnesite vremenski interval ")
        vreme = float(input())
        sekundputa = vreme / 0.001
        for brputa in range(int(sekundputa)):
            y = input(brputa)
            x = 0.001 * brputa
            novisignal.write(str(x) + ":" + str(y) + "\n")
    fajl.close()