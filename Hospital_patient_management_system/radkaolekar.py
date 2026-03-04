import sys
sys.path.append(".")
import spisakpacijenata
import pretrazivanjepobolestima
import  radsasignalima
import soritiranje
def radkaolekar():
    while True:
        print("Dobrodosli doktore!", )
        print(" 1.Sortiranje po imenu i po bolestima;")
        print(" 2.Pretrazite pacijenta po bolesti;")
        print(" 3.Rad sa signalima;")
        print(" 4.Spisak pacijenata;")
        print(" 5.Povratak;")
        print("0.Exit")
        x = input("Unesite redni broj opcije koju zelite: ")
        if x == str(1):
            soritiranje.sortiranje()
        elif x == str(2):
            pretrazivanjepobolestima.ppb()
        elif x == str(3):
            radsasignalima.signali()
        elif x == str(4):
            spisakpacijenata.spisakpacijenata()
        elif x==str(5):
            break
        elif x == str(0):
            exit()
