# Procentenapp - Periode 1

terug_naar_menu = True

while terug_naar_menu == True:
    print()
    print("--- PROCENTEN APP ---")
    print("1. Percentage van een getal uitrekenen")
    print("2. Procentuele toename of afname uitrekenen")
    print("3. Stoppen")
    print("---------------------")
    
    keuze = input("Wat wil je doen? Kies 1, 2 of 3: ")
    
    if keuze == "1":
        print("\n[ Percentage van een getal ]")
        hoeveel_procent = float(input("Hoeveel procent wil je weten?: "))
        totaal_getal = float(input("Van welk getal?: "))
        
        # Berekening: (procent / 100) * het getal
        antwoord = (hoeveel_procent / 100) * totaal_getal
        
        print("Het antwoord is:", antwoord)
        
    elif keuze == "2":
        print("\n[ Procentuele toename of afname ]")
        oud = float(input("Wat was het oude getal?: "))
        nieuw = float(input("Wat is het nieuwe getal?: "))
        
        # Berekening van het verschil
        verschil = nieuw - oud
        procenten = (verschil / oud) * 100
        
        # Afronden op 2 cijfers achter de komma
        procenten_afgerond = round(procenten, 2)
        
        if procenten > 0:
            print("Het is gestegen met " + str(procenten_afgerond) + "%")
        elif procenten < 0:
            print("Het is gedaald met " + str(procenten_afgerond) + "%")
        else:
            print("Er is niks veranderd (0%).")
            
    elif keuze == "3":
        print("\nDoei! Het programma stopt nu.")
        terug_naar_menu = False
        
    else:
        print("\nDat is geen geldige keuze. Probeer het nog eens!")