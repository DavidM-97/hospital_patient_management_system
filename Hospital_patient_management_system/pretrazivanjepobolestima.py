def ppb():
    fajl = open("pacijenti.txt", "r")
    print("Unesite rec ili deo reci za pretragu")
    bolest = input()
    for red in fajl:
        elementi = red.strip().split("|")
        petielement = elementi[4]
        x = petielement.find(bolest)
        if x != -1:
            print("ime:            ", elementi[0])
            print("prezime:        ", elementi[1])
            print("jmbg:           ", elementi[2])
            print("Datum rodjenja: ", elementi[3])
            print("diagnoza:       ", elementi[4])
        else:
            pass
    fajl.close()