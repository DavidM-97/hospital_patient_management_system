import sys
sys.path.append(".")
import dodavanjepacijenata
def sistempacijent():
    while True:
        print("Sistem za pacijenta")
        print("  1.Prijva kod lekara;")
        print("  2.Povratak;")
        print(" 0.Exit")
        x=input("Unesite redni broj opcije koju zelite: ")
        if x==str(1):
            dodavanjepacijenata.prijavapacijenata()
        elif x==str(2):
            break
        elif x==str(0):
            exit()
