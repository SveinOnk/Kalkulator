# Kalkulator.py
tall1 = int(input("Kalkulator skriv inn det førte tallet:"))
tall1 = tall1
tegn = input("skriv inn +,-,*,/")
tegn = tegn
tall2 = int(input("skriv inn det andre tallet: "))
tall2 = tall2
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
else: 
    print ("feil type tegn")









