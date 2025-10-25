import random
#Faqat ekranga chiqarish uchun  
print("\n Don-Don Zikki o'yiniga xush kelibsiz")
print("1. Quduq") 
print("2. Qaychi")  
print("3. Qog'oz")

count_user = 0
count_komp = 0
count_teng = 0

lst = ["Quduq", "Qaychi", "Qog'oz"]

while 1:
    son = random.randint(1, 3)
    a = int(input("Iltimos, Tanlovingizni Kiriting (1-3): "))
    for i in range(len(lst)):
        if a == 1:
            print(f"Sizning tanlovingiz: {lst[0]}")
            break
        elif a == 2:
            print(f"Sizning tanlovingiz: {lst[1]}")
            break
        elif a == 3:
            print(f"Sizning tanlovingiz: {lst[2]}")
            break
        else:
            break
    for i in range(len(lst)):
        if son == 1:
            print(f"Kompyuterning tanlovi: {lst[0]}")
            break
        elif son == 2:
            print(f"Kompyuterning tanlovi: {lst[1]}")
            break
        elif son == 3:
            print(f"Kompyuterning tanlovi: {lst[2]}")
            break
        else:
            break
            
    if a == 1 and son == 2 or a == 2 and son == 3 or a == 3 and son == 1:
        print("Natija: Siz yutdingiz!")
        count_user += 1
    elif a == son:
        print("Teng!")
        count_teng += 1
    elif a not in [1, 2, 3]:
        print("Noto'g'ri son kiritingiz: ")
        continue
    else:
        print("Kompyuter Yutdi! ")
        count_komp += 1
    
    b = input("Yana o'ynashni hohlaysizmi? (h/y): ")
    if b == 'h':
        continue
    elif b == 'y':
        print("------O'yin tugadi!------")
        print(f"---Siz yutdingiz {count_user} marta!---")
        print(f"---Kompyuter {count_komp} marta yutdi!---")
        print(f"---Tenglik {count_teng} marta!---")
        break