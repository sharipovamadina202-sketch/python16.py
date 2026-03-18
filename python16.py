while True:
    print("1.ozbek tili")
    print("2.rus tili")
    til = int(input()) 
    balans = 0
    if til == 1:
           print("1. balans")
           print("2.balansni toldirish")
           menu2 = int(input())
           if menu2 == 1:
                print("balans:", balans)
           if menu2 == 2:
                print("sumani kiriting:")
                balans = balans + int(input())
    if til == 2:
        print("1.баланс")
        print("2.пополнит баланс")