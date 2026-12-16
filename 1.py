import random

karten_vorrat = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Bube', 'Dame', 'König', 'Ass']


def wert_insgesamt(karten):
    bildkarten = {'Bube', 'Dame', 'König'}
    wert = 0
    for karte in karten:
        if karte in bildkarten:
            wert += 10
        elif karte == 'Ass':
            wahl = ''
            while wahl not in {'11', '1'}:
                wahl = input('Ass-Wert wählen (11/1): ')
            wert += int(wahl)
        else:
            wert += int(karte)
    return wert


def spielen():
    spieler_karten = [random.choice(karten_vorrat), random.choice(karten_vorrat)]
    dealer_karten = [random.choice(karten_vorrat), random.choice(karten_vorrat)]

    print(f'Dealer hat: {dealer_karten[0]} und eine verdeckte Karte.')

    while True:
        spieler_wert = wert_insgesamt(spieler_karten)
        print(f'Deine Karten: {spieler_karten} (Wert: {spieler_wert})')

        if spieler_wert > 21:
            print('Überkauft! Du hast verloren. Geld her!')
            return
        if spieler_wert == 21:
            print('21!')
            break

        zug = input('1: Stand | 2: Ziehen: ')
        if zug == '2':
            spieler_karten.append(random.choice(karten_vorrat))
        elif zug == '1':
            break

    dealer_wert = wert_insgesamt(dealer_karten)
    while dealer_wert < 17:
        dealer_karten.append(random.choice(karten_vorrat))
        dealer_wert = wert_insgesamt(dealer_karten)

    print(f'\nKarten des Dealers: {dealer_karten} (Wert: {dealer_wert})')

    if dealer_wert > 21 or spieler_wert > dealer_wert:
        print('Du hast gewonnen!')
    elif spieler_wert < dealer_wert:
        print('Der Dealer hat gewonnen!')
    else:
        print('Unentschieden!')


while True:
    aktion = input('\n1: Spielen | 2: Beleidigen | 3: Beenden -> ')
    if aktion == '1':
        spielen()
    elif aktion == '2':
        print('Arschloch')
    elif aktion == '3':
        break
