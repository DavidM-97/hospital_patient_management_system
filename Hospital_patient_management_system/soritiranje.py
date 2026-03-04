def sortiranje():
    while True:
        print(" 1.Sortiranje po imenu;")
        print(" 2.Sortiranje po prezimenu;")
        print(" 3.Sortiranje po dijagnozi;")
        print("4.Povratak")
        x=input("Unesite redni broj radnje koju zelite: ")
        spisakpac = open("pacijenti.txt", "r")
        ime=[]
        prezime=[]
        dijagnoza=[]
        for spisak in spisakpac:
            splitovanispisak = spisak.split("|")
            ime.append(splitovanispisak[0])
            prezime.append(splitovanispisak[1])
            dijagnoza.append(splitovanispisak[4])
        if x==str(1):
            sortpoimenu=sorted(ime, key=str.lower )
            print("Sortirana imena pacijenata")
            for i in sortpoimenu:
                print(i)
        elif x==str(2):
            sortpoprezimenu=sorted(prezime,key=str.lower)
            print("Sortirana prezimena pacijenata")

            for i in sortpoprezimenu:
                print(i)
        elif x==str(3):
            sortpodiag=sorted(dijagnoza,key=str.lower)
            print("Sortiranae dijagnoze pacijenata")

            for i in sortpodiag:
                print(i)
        elif x==str(4):
            break
        spisakpac.close()
