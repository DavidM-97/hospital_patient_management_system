def spisakpacijenata():
    spisakpac = open("pacijenti.txt", "r")
    for spisak in spisakpac:
        splitovanispisak = spisak.split("|")
        print("Ime pacijenta je ", splitovanispisak[0] + "\n" + "Prezime pacijenta je", splitovanispisak[1])
    spisakpac.close()