# Kalkulator.py
fortsett = True

while (fortsett):
    tegn = input("kalkulator: hvilken funksjon vill du bruke? +,-,*,/,%: ")
    tall1 = float(input("skriv inn det førte tallet:"))
    tall2 = float(input("skriv inn det andre tallet: "))
    if tegn == "+":
        print (tall1, tegn, tall2, "=", tall1 + tall2)
    elif tegn == "-": 
        print (tall1, tegn, tall2, "=", tall1 - tall2)
    elif tegn == "*": 
        print (tall1, tegn, tall2, "=", tall1 * tall2)
    elif tegn == "/": 
        print (tall1, tegn, tall2, "=", tall1 / tall2)
    
    elif tegn == "**":
        print (tall1, tegn, tall2, "=", tall1 ** tall2)

    elif tegn == "%":
        print(tall1, "av", tall2, "=", (tall1 / tall2) * 100, "%")

    else: 
        print ("feil type tegn")

    fortsette = input("Vill du forsette?") 
    if fortsette == "nei":
        fortsett = False










