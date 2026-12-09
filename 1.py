import random

karten_vorrat = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 'Bube', 'Dame', 'König', 'Ass']

def karten_ziehen():
    gezogene_karten = []
    while len(gezogene_karten) < 2:
        karte = random.choice(karten_vorrat)
        gezogene_karten.append(karte)

    print(f'Deine Karten sind: {gezogene_karten}')
    return gezogene_karten

aktion = ''
gueltige_aktionen = {'1', '2'}
print('--Willkommen beim BlackJack!--\n1: Spielen, 2: Beieldigen')

while True:
    aktion = input('Wähle eine Aktion: ')
    if aktion not in gueltige_aktionen:
        print('Gib einen gültigen Wert ein')
    if aktion == '1':
        karten_ziehen()
    elif aktion == '2':
        print('Arschloch')