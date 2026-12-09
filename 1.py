import random
karten_liste = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 'Bube', 'Dame', 'König', 'Ass']

def Karten_ziehen():
    Karten = []
    Karten_liste = []
    while len(Karten_liste) < 2:
        Karte = random.choice(karten_liste)
        Karten_liste.append(Karte)

    print(f'Deine Karten sind {Karten_ziehen()}')

aktion = ''
gueltige_aktionen = {'1'}
print('--Willkommen beim BlackJack!--\n1: Spielen')
while aktion not in gueltige_aktionen:
    aktion = input(str('Wähle eine Aktion: '))
    if aktion not in gueltige_aktionen:
        print('Gib einen gültigen wert ein')
    if aktion in gueltige_aktionen:
        Karten_ziehen()