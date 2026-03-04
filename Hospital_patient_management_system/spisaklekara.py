def spisaklekara():
    spisaklekara = open("lekarizalogin.txt", "r")
    for spisak in spisaklekara:
        splitovanspisak = spisak.split("|")
        prvideo = splitovanspisak[0]
        ime = prvideo.split(":")
        print("Ime", ime[0] + "\n" + "Prezime", ime[1])
    spisaklekara.close()