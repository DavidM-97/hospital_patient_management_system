import sys
sys.path.append(".")
import admindod
def administrator():
    while True:
        print("Dobro dosli admine")
        print(" 1.Dodavanje lekara;")
        print(" 2.Povratak;")
        print("0.Exit")
        x = input()
        if x==str(1):
            admindod.admindod()
        elif x==str(2):
            break
        elif x==str(0):
            exit()
