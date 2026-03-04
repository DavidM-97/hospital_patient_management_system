def osop():
    print("Otvaranje signala odredjenog pacijeta")
    fajlpac = open("pacijenti.txt", "r")
    jmbg = input("Unesite jmbg pacijenta od kojeg zelite signal")
    for red in fajlpac:
        jedmbg = red.strip().split("|")
        samojmbg = jedmbg[2]
        sig = red.strip().split("|")[5]
        if jmbg == samojmbg:
            if sig == "nema":
                print("Pacijent nema prikljucen ekg signal")
            else:
                print(sig)
                nazfajl = open(sig, "r")
                import matplotlib.pyplot as plt
                x = []
                y = []
                for i in nazfajl:
                    red = i.strip().split(":")
                    x.append(red[0])
                    y.append(red[1])
                plt.plot(x, y)
                plt.show()
        else:
            pass
