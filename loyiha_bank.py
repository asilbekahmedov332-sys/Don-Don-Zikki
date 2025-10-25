import random

print("Xush kelibsiz: ")
key = 1111

balance = random.randint(100000, 10000000)
while 1:
    karta = input("\nKartangizni nomini kiriting: ")
    karta_pass = int(input("Kartangizni kodini kiriting: "))
    if karta_pass == key:
        print("1. Parolni o'zgartirish: ")
        print("2. Balansini ko'rish: ")
        print("3. Pul yechib olish: ")
        print("4. Pul solish: ")
        print("5. Pul o'tkazish: ")
    else:
        print("Parol noto'g'ri: ")
        continue
    variant_tanlash = int(input("Iltimos Tanlovingizni kiriting (1...5): "))
    if variant_tanlash == 1:
        new_pass = int(input("Yangi parolni kiriting: "))
        if len(str(new_pass)) == 4:
            key = new_pass 
            print("Parol o'zgartirildi! ")
            continue
        else:
            print("Parol juda ham sus")
            continue
    elif variant_tanlash == 2:
        print(f"Sizning balansingiz {balance} so'm")
        continue
    elif variant_tanlash == 3:
        print("1. 100000")
        print("2. 200000")
        print("3. 400000")
        print("4. 600000")
        print("5. 800000")
        print("6. Boshqa summa")
        pul_tanlash = int(input("Iltimos Tanlovni kiriting: "))
        if pul_tanlash > 0:
            if pul_tanlash == 1:
                balance = balance - (100000 + (100000 * 0.01))
                continue
            elif pul_tanlash == 2:
                balance = balance - (200000 + (200000 * 0.01))
                continue
            elif pul_tanlash == 3:
                balance = balance - (400000 + (400000 * 0.01))
                continue
            elif pul_tanlash == 4:
                balance = balance - (600000 + (600000 * 0.01))
                continue
            elif pul_tanlash == 5:
                balance = balance - (800000 + (800000 * 0.01))
                continue
            elif pul_tanlash == 6:
                pull_kirit = int(input("Summa kiriting: "))
                if balance > pull_kirit:
                    balance = balance - (pull_kirit + (pull_kirit * 0.01)) 
                    continue
                else:
                    print("Mablag' yetarliy emas! ")
                    continue
        else:
            print("Mablag' yetarliy emas! ")
            continue
    elif variant_tanlash == 4: 
        pul_solish = int(input("Solmoqchi pulingizni miqdorini kiriting: "))
        if pul_solish > 1000:
            balance = balance + (pul_solish - (pul_solish * 0.01))
            print("Pul tushdi!\n")
            continue
        else:
            print("Pul miqdori kam! Iltimos 1000 so'mdan ko'p pul kiriting: ")
            continue
    
    elif variant_tanlash == 5:
        boshqa_karta = int(input("Karta raqam kiriting: "))
        if len(str(boshqa_karta)) == 16:
            pul_otkazish = int(input("O'tkazmoqchi bo'lgan pulingizni kiriting: "))
            if balance > pul_otkazish:
                balance = balance - (pul_otkazish - (pul_otkazish * 0.01))
                print("Pul muvafaqiyatliy tushdi!\n")
                continue
            else:
                print("Pul miqdori kam!")
                continue
        else:
            print("Karta raqam notogri!")
            continue
    else:
        print("Bunday variand yo'q")
        continue
