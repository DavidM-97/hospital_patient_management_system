import sys
sys.path.append(".")
import peglanjesignala
def promizgsig():
    while True:
        print("RAD SA SIGNALIMA")
        print(" 1.Peglanje signala;")
        print(" 2.Pomerite nanize elongacije signala;")
        print(" 3.Pomerite navise elongacije signala;")
        print(" 4.Povecate;")
        print(" 5.Smanjite;")
        print(" 6.Odsecanje;")
        print(" 7.Podaci o signalu;")
        print("8.Povratak")
        rad = input("Unesite redni broj ranje koju zelite: ")
        if rad == str(1):
            ekgFajl=input("Unesite naziv fajla koji zelite peglati: ")
            peglanjesignala.ucitavanjeSignala(ekgFajl)
            peglanjesignala.filtriranjeSignala(ekgFajl)
        elif rad == str(2):
            fajl = input("Unesite ime fajla koji zelite pomerite nanize: ")
            nazfajl = open(fajl, "r")
            smanjenje = float(input("Unesite za koliko zelite da pomerite signal: "))
            import matplotlib.pyplot as plt
            x = []
            y = []
            for i in nazfajl:
                red = i.strip().split(":")
                x.append(red[0])
                y.append(red[1])
            yl = []
            for b in y:
                ykomp = float(b) - smanjenje
                yl.append(ykomp)
            plt.plot(x, yl)
            plt.show()

        elif rad == str(3):
            fajl = input("Unesite ime fajla koji zelite pomerite navise: ")
            nazfajl = open(fajl, "r")
            smanjenje = float(input("Unesite za koliko zelite da pomerite signal: "))
            import matplotlib.pyplot as plt
            x = []
            y = []
            for i in nazfajl:
                red = i.strip().split(":")
                x.append(red[0])
                y.append(red[1])
            yl = []
            for b in y:
                ykomp = float(b) + smanjenje
                yl.append(ykomp)
            plt.plot(x, yl)
            plt.show()

        elif rad == str(4):
            fajl = input("Unesite ime fajla koji zelite povecate: ")
            nazfajl = open(fajl, "r")
            smanjenje = float(input("Unesite za koliko zelite da povecate signal: "))
            import matplotlib.pyplot as plt
            x = []
            y = []
            for i in nazfajl:
                red = i.strip().split(":")
                x.append(red[0])
                y.append(red[1])
            yl = []
            for b in y:
                ykomp = float(b) * smanjenje
                yl.append(ykomp)
            plt.plot(x, yl)
            plt.show()

        elif rad == str(5):
            fajl = input("Unesite ime fajla koji zelite da smanjite: ")
            nazfajl = open(fajl, "r")
            smanjenje = float(input("Unesite za koliko zelite da smanjite signal: "))
            import matplotlib.pyplot as plt
            x = []
            y = []
            for i in nazfajl:
                red = i.strip().split(":")
            x.append(red[0])
            y.append(red[1])
            yl = []
            for b in y:
                ykomp = float(b) / smanjenje
            yl.append(ykomp)
            plt.plot(x, yl)
            plt.show()

        elif rad == str(6):
            fajl = input("Unesite ime fajla koji zelite da smanjite: ")
            nazfajl = open(fajl, "r")
            gornjagranica = float(input("Unesite gornju granicu za odsecanje: "))
            donjagranica = float(input("Unesite donju granicu za odsecanje: "))

            import matplotlib.pyplot as plt
            x = []
            y = []
            for i in nazfajl:
                red = i.strip().split(":")
                x.append(red[0])
                y.append(red[1])
            yl = []

            for b in y:
                ykomp = float(b)
                if ykomp >= gornjagranica:
                    ykomp = gornjagranica
                    yl.append(ykomp)
                elif ykomp <= donjagranica:
                    ykomp = donjagranica
                    yl.append(ykomp)
                else:
                    yl.append(ykomp)
            plt.plot(x, yl)
            plt.show()

        elif rad == str(7):
            fajl = input("Unesite ime fajla koji zelite da smanjite: ")
            nazfajl = open(fajl, "r")
            x = []
            y = []
            for i in nazfajl:
                red = i.strip().split(":")
                x.append(red[0])
                y.append(red[1])
            by = len(y)
            suma = 0
            mx = 0
            mn = 0
            for b in y:
                ykomp = float(b)
                if (ykomp) > (mx):
                    mx = ykomp
                if ykomp < mn:
                    mn = ykomp
                suma = suma + ykomp
            print("Maxksimum", mx)
            print("Minimum", mn)
            print("Suma", suma)
            print("Srednja vrednost:", suma / by)
        elif rad == str(8):
            break
