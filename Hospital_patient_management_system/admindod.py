import sys
sys.path.append(".")
import dodavanjelekara
def admindod():
    for i in range(3):
        password = input("ADMINISTRATOR \n password:")
        if password == "admin":
            print("Dodavanje lekara")
            dodavanjelekara.dodavanjelekara()
            break