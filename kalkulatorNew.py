# Kalkulator.py
fortsett = True
resultater = []
tall1 = True
beholde = False
sant = True
sant2 = True



while (fortsett):
        while (sant2):
            tegn = input("kalkulator: hvilken funksjon vill du bruke? +,-,*,/,%,: ")
            if tegn in ("+", "-", "*", "/", "%", "**",):
                break
            print("feil type tegn:")
        if beholde == True:
            tall1 = resultater[-1]
        else:
            tall1 = float(input("skriv inn det første tallet: "))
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
            print ("feil type tegn:")
            if beholde2 in (tall1+tall2, tall1-tall2, tall1*tall2, tall1/tall2, tall1/tall2*100):
                    beholde2 == True

        while (sant):
            pånytt = input("meny: vise log (a), slette log (b), bruke svar (c), lukk meny (d) avslutt program (e).")
            if pånytt == "a":
                print(resultater)
            elif pånytt == "b":
                resultater = []
            elif pånytt == "d":
                break
            elif pånytt == "c":
                beholde2 = True
            elif pånytt == "e":
                fortsett = False
                break
            else:
                break




        

