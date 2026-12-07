# Kalkulator.py
fortsett = True
resultater = []
tall1 = True
beholde = False
[-1] = resultater2


while (fortsett):
    tegn = input("kalkulator: hvilken funksjon vill du bruke? +,-,*,/,%: ")
    if beholde == True:
        tall1 = resultater2

    else:
        tall1 = float(input("skriv inn det førte tallet: "))
    tall2 = float(input("skriv inn det andre tallet: "))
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
        print ("feil type tegn: ")

    spørre = input("vise log?: ")
    if spørre == "ja":
        print (resultater)

    spørre2 = input("slette log: ")
    if spørre2 =="ja":
        resultater = []
    if spørre2 == "ja":
        spørre2 = True

    fortsette = input("Vill du forsette/prøve igjen?: ")
    if fortsette == "nei":
        fortsett = False
        break
   
    
    svar = str(input("bruke forrige resultat?: "))
    if svar == "ja":
        beholde = True
    elif svar == "nei":
        beholde = False


    

