import random 

def feed_back(a,b):
     '''
     denna funktion står för kontroll av det gissade numret i relation till det fram slumpade nummret.
     '''
     resultat = [""] * 4
     kvarvarande = []
     for index, tal in enumerate(b):
        if int(a[index]) == tal:
            resultat[index] = "✅"
        else:
             kvarvarande.append(tal)
     for index, siffra in enumerate(a):
          if resultat[index] == "":
               if int(siffra) in kvarvarande:
                    resultat[index] = "✔"
                    kvarvarande.remove(int(siffra))
     return "".join(resultat)      
def slump_tal(txt):
    möjliga_tal = [1,2,3,4,5,6]
    lst_ut_enkel = []
    lst_ut_svår = []
    while True:
            try:
                x = int(input(txt))
                if x not in {1,2}:
                    print("ogiltigt välj 1 eller 2")
                    continue
                elif x == 1:
                        for i in range(0,4):
                            lst_ut_enkel.append(möjliga_tal.pop(random.randint(0,(len(möjliga_tal)-1))))
                        return lst_ut_enkel
                elif x == 2:
                        for i in range(0,4):
                            lst_ut_svår.append(random.randint(1,6))
                        return lst_ut_svår
            except ValueError:
                   print("ogiltigt")
    
    '''
    Denna funktion står för säker inmatning av val för svårihetsgrad och 
    slumpar fram talen till den enkla listan men även den svåra 
    '''
def inmat(txt):
    while True:
        x = input(txt)
        if  len(x) != 4 or not x.isdigit() or not all(1 <= int(siffra) <= 6 for siffra in x):
            print("ogiltigt")
            continue
        else:
            return x
    '''
    denn funtion är säker inmatning för gissningar ^^^^^^^. 
    '''
def igen(txt):
    while True:
        x = input(txt).lower()
        if x in ["j","n"]:
             return x
        else:
             print("ogiltigt")
    '''
    säker in mat för j eller n
    '''

while True:
    x = 0
    Ut_lst = [" "," "," "," "," "," "," "," "," "," "," "," "]
    slumpat_tal = slump_tal("välj lätt (1) eller svår (2) --> ")
    while True:
        gissning = inmat("gissa en 4 siffrig komenation tack")
        Ut_lst[x] = gissning + " " +feed_back(gissning,slumpat_tal) # här ska en kolla sak in   
        x+=1
        print(f"drag# {"Drag":>9}  {"Feedback":>18}\n {"-"*35} ")
        for i in range (12,0,-1):
        # men bara på plats 1 vill jag skriva. 
                print (f"{i:>3}#,    {Ut_lst[i-1]} \n")
        if feed_back(gissning,slumpat_tal) == 4 * "✅":
                        print(f"grattis du van koden var {slumpat_tal}")
                        break
        elif x >= 12: 
            print(f"du har tyvär slut på gissningar koden var {slumpat_tal}")
            break
    if igen("vill du spela igen j/n ---> ") == "j":
         continue
    else:
         break