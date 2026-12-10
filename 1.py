import random

karten_vorrat = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Bube', 'Dame', 'König', 'Ass']

def karten_ziehen():
    gezogene_karten = []
    dealer_karten = []
    while len(dealer_karten) < 2:
        dealer_karte = random.choice(karten_vorrat)
        if dealer_karte == 'Ass':
            dealer_karten.remove('Ass')
        dealer_karten.append(dealer_karte)
    while len(gezogene_karten) < 2:
        karte = random.choice(karten_vorrat)
        gezogene_karten.append(karte)

    print(f'Die Karten deines Dealers sind: {dealer_karten}.\nInsgesamter Wert: {wert_insgesamt(dealer_karten)}')
    print(f'Deine Karten sind: {gezogene_karten}.\nInsgesamter wert: {wert_insgesamt(gezogene_karten)}')

    nächster_zug = ''
    gultige_inputs = {'1', '2'}
    while nächster_zug not in gultige_inputs:
        print('wähle eine Aktion\n 1: Stand | 2: Ziehen')
        nächster_zug = input(str('Deine Aktion: '))
        if nächster_zug not in gultige_inputs:
            print('wähle eine gültige aktion')





aktion = ''
gueltige_aktionen = {'1', '2'}
print('--Willkommen beim BlackJack!--\n1: Spielen, 2: Beieldigen')

def wert_insgesamt(list):
    wahl = ''
    x = ''
    Bildkarten = {'Bube', 'Dame', 'König'}
    wertliste = []
    for i in list:
        if i in Bildkarten:
            x = 10
            wertliste.append(x)
        elif i == 'Ass':
            elf_oder_eins = {'11', '1'}
            while wahl not in elf_oder_eins:
                print('Entscheide, ob dein Ass 11 oder 1 wert ist.')
                wahl = input(str('11/1: '))
                if wahl not in elf_oder_eins:
                    print('Gib einen gültigen Wert ein.')
                if wahl in elf_oder_eins:
                    wertliste.append(int(wahl))
        elif i in {'2', '3', '4', '5', '6', '7', '8', '9', '10'}:
            x = i
            wertliste.append(int(x))
    wert = sum(wertliste)
    return wert

while True:
    aktion = input('Wähle eine Aktion: ')
    if aktion not in gueltige_aktionen:
        print('Gib einen gültigen Wert ein.')
    if aktion == '1':
        karten_ziehen()
    elif aktion == '2':
        print('Arschloch')