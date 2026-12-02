# Kalkulator.py
fortsett = True
resultater = []



while (fortsett):
    tegn = input("kalkulator: hvilken funksjon vill du bruke? +,-,*,/,%: ")
    tall1 = float(input("skriv inn det førte tallet:"))
    tall2 = float(input("skriv inn det andre tallet:"))
    resultater = float(input("Bruke resultat?"))
    if resultater == "ja":
        print (resultater, tegn, tall2, "=", resultater + tall2)
    if tegn == "+":
        print (tall1, tegn, tall2, "=", tall1 + tall2)
        resultater.append(tall1+tall2)
    elif tegn == "-": 
        print (tall1, tegn, tall2, "=", tall1 - tall2)
        resultater.append(tall1-tall2)
    elif tegn == "*": 
        print (tall1, tegn, tall2, "=", tall1 * tall2)
        resultater.append(tall1*tall2)
    elif tegn == "/": 
        print (tall1, tegn, tall2, "=", tall1 / tall2)
        resultater.append(tall1/tall2)
    elif tegn == "**":
        print (tall1, tegn, tall2, "=", tall1 ** tall2)
        resultater.append(tall1**tall2)

    elif tegn == "%":
        print(tall1, tegn, tall2, "=", (tall1 / tall2) * 100, "%")
        resultater.append((tall1/tall2)*100)


    
    else: 
        print ("feil type tegn:")

    spørre = input("vise log?")
    if spørre == "ja":
        print (resultater)

    spørre2 = input("slette log")
    if spørre2 =="ja":
        resultater = []


    fortsette = input("Vill du forsette/prøve igjen?") 
    if fortsette == "nei":
        fortsett = False
