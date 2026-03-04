import sys
sys.path.append(".")
import otvaranjesignalaodredjenogpacijenta
import promenaizgledasignala
def signali():
    while True:
        print("Rad sa ekg signalima")
        print(" 1.Pregled signala po zelji;")
        print(" 2.Pregled signala pacijenata;")
        print(" 3.Promena izgleda signala;")
        print("4.Povratak")
        z=input("Unestie redni broj opcije koju zelite: ")
        if z==str(1):
            fajl=input("Uneiste naziv signala koji zelite otvoriti: ")
            signalfajl=open(fajl,"r")
            import matplotlib.pyplot as plt
            x = []
            y = []
            for i in signalfajl:
                red = i.strip().split(":")
                x.append(red[0])
                y.append(red[1])
            plt.plot(x, y)
            plt.show()
        elif z==str(2):#otvaranje signala odredjeog pacijenta
            otvaranjesignalaodredjenogpacijenta.osop()
        elif z==str(3):
            promenaizgledasignala.promizgsig()
        elif z==str(4):
            break

