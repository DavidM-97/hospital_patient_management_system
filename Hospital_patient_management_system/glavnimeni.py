import sys
sys.path.append(".")
import sistemlekar
import sistempacijent
import admin
def pocetak():
    while True:
        print("DOBRO DOSLI! \n")
        print("Odaberite zeljenu radnju :")
        print("  1.Ulaz u sistem (Lekar);")
        print("  2.Ulaz u sistem (Pacijent);")
        print("  3.admin;")
        print(" 0.Exit")
        x = (input("Izabrali ste broj : "))
        if (x == str(1)):
            sistemlekar.sistemlekar()
        elif (x == str(2)):
            sistempacijent.sistempacijent()
        elif (x == str(3)):
            admin.administrator()
        elif (x == str(0)):
            exit()
