import random

win = 0
forsøk = 0


tilfeldigTall = random.randint(0,100)

while win < 1:
        gjett = int(input('Gjett hva tallet er'))
        forsøk += 1
        if gjett == tilfeldigTall:
                print('du vant')
                win = 1
        elif gjett < tilfeldigTall:
                print('tallet er høyere')

        elif gjett > tilfeldigTall:
                print('tallet er mindre')
        if forsøk == 5:
                win = 1
                print("Du har brukt alle forsøkene dine")

        

else: print('beklager du har brukt opp alle forsøkene')



        
# else: "du gjetta feil"
# pakke det inn i en løkke