import random

while True:
    print("\nVali ülesanne:")
    print("1-7 tunnitöödd")
    print("8")
    print("13")
    print("17")
    print("28")
    print("31")
    print("0 - väljumiseks")

    valik = input("Sisesta ülesande number: ")

    if valik == "1":
        print("Sisestatakse 15 arvu. Määrata, mitu neist on täisarvud.")

        summa = 0
        i = 1

        while i <= 15:
            arv = float(input("Sisesta arv: "))

            if arv == int(arv):
                summa += 1
            i += 1

        print("Täisarve on:", summa)

    elif valik == "2":
        print("Leia naturaalarvude summa vahemikus 1 kuni A.")

        A = int(input("Sisesta arv A: "))
        summa = 0
        i = 1

        while i <= A:
            summa = summa + i
            i += 1

        print("Summa on:", summa)

    elif valik == "3":
        print("Sisestatakse 8 arvu. Leia positiivsete arvude korrutis.")

        korrutis = 1
        i = 1

        while i <= 8:
            arv = float(input("Sisesta arv: "))

            if arv > 0:
                korrutis = korrutis * arv

            i += 1

        print("Positiivsete arvude korrutis on:", korrutis)

    elif valik == "4":
        print("Arvude ruudud vahemikus 10 kuni 20.")

        i = 10

        while i <= 20:
            print(i, "ruut on", i * i)
            i += 1

    elif valik == "5":
        print("Leia negatiivsete arvude summa.")

        N = int(input("Sisesta N: "))
        summa = 0
        i = 1

        while i <= N:
            arv = float(input("Sisesta arv: "))

            if arv < 0:
                summa = summa + arv

            i += 1

        print("Negatiivsete arvude summa on:", summa)

    elif valik == "6":
        print("Leia negatiivsete, positiivsete ja nullide arv.")

        N = int(input("Mitu arvu sisestad: "))

        negatiivsed = 0
        positiivsed = 0
        nullid = 0

        i = 1

        while i <= N:
            arv = float(input("Sisesta arv: "))

            if arv < 0:
                negatiivsed += 1
            elif arv > 0:
                positiivsed += 1
            else:
                nullid += 1

            i += 1

        print("Negatiivseid:", negatiivsed)
        print("Positiivseid:", positiivsed)
        print("Nulle:", nullid)

    elif valik == "7":
        print("Leia K-ga jaguvad arvud vahemikus A kuni B.")

        A = int(input("Sisesta A: "))
        B = int(input("Sisesta B: "))
        K = int(input("Sisesta K: "))

        i = A

        while i <= B:
            if i % K == 0:
                print(i)

            i += 1

    # ISeseisev töö

    elif valik == "8":
        print("Tollide teisendamine sentimeetriteks.")

        toll = 1

        while toll <= 20:
            cm = toll * 2.5
            print(toll, "tolli =", cm, "cm")
            toll += 1

    elif valik == "13":
        print("Leia arvud 100 kuni 1000, mis jaguvad 7-ga.")

        arv = 100
        summa = 0
        kogus = 0

        while arv <= 1000:
            if arv % 7 == 0:
                print(arv)
                summa = summa + arv
                kogus += 1

            arv += 1

        print("Arvude kogus:", kogus)
        print("Arvude summa:", summa)

    elif valik == "17":
        print("Korrutustabel.")

        arv = int(input("Sisesta arv: "))

        i = 1

        while i <= 9:
            print(arv, "*", i, "=", arv * i)
            i += 1

    elif valik == "28":
        print("Mini-loterii.")

        salajane = random.randint(1, 10)
        katsed = 0

        while True:
            arv = int(input("Arva arv 1 kuni 10: "))
            katsed += 1

            if arv == salajane:
                print("Õige!")
                print("Arvasid ära", katsed, "katsega.")
                break
            elif arv < salajane:
                print("Suurem!")
            else:
                print("Väiksem!")

    elif valik == "31":
        print("Spongi Bob praeb kotlette.")

        K = int(input("Mitu kotletti on kokku: "))
        M = int(input("Mitu kotletti mahub pannile: "))

        panne = 0

        while K >= M:
            K = K - M
            panne += 1

        print("Täis panne:", panne)
        print("Viimasele pannile jääb:", K, "kotletti")

    elif valik == "0":
        print("Väljumine...")
        break

    else:
        print("Vale valik!")