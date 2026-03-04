import sys
sys.path.append(".")
import spisaklekara
import prijavljvanjelekara
import radkaolekar
def sistemlekar():

    while True:
        print("Sistem za lekare")
        print("  1.Spisak lekara;")
        print("  2.Prijavljivanje kao doktor;")
        print("  3.Povratak;")
        print(" 0.Exit")
        x = (input("Unesite redni broj opcije koju zelite : "))
        if (x == str(1)):
            spisaklekara.spisaklekara()
        elif (x == str(2)):
            y=prijavljvanjelekara.prijavljivanjelekara()
            if y==0:
                exit()
            else:
                print(y)
                radkaolekar.radkaolekar()

        elif (x == str(3)):
            print(x)
            break
        elif (x == str(0)):
            exit()