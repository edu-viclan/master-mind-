# nu sk det finns ett master mind spel. där det ska finnas 2 olika lägen ett svårtare, lätt
# det svåra ska kunna ha ex 6691 
# det lätta ska inte kunn ha samm av 2 siftror ex: ej (6691) utan 6712 ( har inte 2 av samma)
import random 
Ut_lst = [" "," "," "," "," "," "," "," "," "," "," "," "]
x = 0

#✔️✅✔☐


# funktionen som väljer svårighets grad. 1(enkel) eller 2(svår) 
def inmat_LeS(txt):
      while True:
               try:
                    x = int(input(txt))
                    if x not in [1,2]:
                        print("ogiltigt välj 1 eller 2")
                        continue
                    elif x == 1:
                          return 1
                    elif x == 2:
                          return 2
               except ValueError:
                   print("ogiltigt")
'''
Denna funktion står för säker inmatning av val för svårihetsgrad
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
def num_svår(): 
    lst_ut = []
    for i in range(0,4):
        lst_ut.append(random.randint(1,6))
    return lst_ut
'''
denna funktion slumpar fram talen till den svåra listan
'''
def num_enkel(): # leornado gjorde funktioenn :D   yay 
      #alt ska köras 4 gånger. 
    möjliga_tal = [1,2,3,4,5,6]
    fack_tal = []
    for i in range(0,4):
        # jag har nu plockat ut ett tal från listan 
        fack_tal.append(möjliga_tal.pop(random.randint(0,(len(möjliga_tal)-1))))
      #jag behöver ja poulationen av listan 
    return fack_tal
'''
denna funktion slumpar fram talen till den enkla listan
'''
# UI building. 
# huvud program yay :D 
if inmat_LeS("välj lätt(1) eller svårt(2)---> ") == 1:
        slump_tal = num_enkel()
else:
        slump_tal = num_svår()
while True:
    feed_back = ""
    gissning = inmat("gissa en 4 siffrig komenation tack")
    if gissning  == enumerate(slump_tal): 
                feed_back += 4 * "✅"
                break
    for index, tal in enumerate(slump_tal):
        if int(gissning[index]) == tal: # rätt 
            feed_back += "✅"
        elif int(gissning[index]) in slump_tal: # bara finns med 
            feed_back += "✔"
    Ut_lst[x] = gissning + " " +feed_back # här ska en kolla sak in   
    x+=1
    print(f"drag# {"Drag":>9}  {"Feedback":>18}\n {"-"*35} ")
    for i in range (12,0,-1):
    # men bara på plats 1 vill jag skriva. 
            print (f"{i:>3}#,    {Ut_lst[i-1]} \n")
    