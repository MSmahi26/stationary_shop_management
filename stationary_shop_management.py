from datetime import datetime
import colorama
from colorama import Fore,Back,Style
colorama.init(autoreset=True)
print(Fore.WHITE+Back.BLACK+33*"=",Fore.RED+Back.BLACK+" STATIONARY SHOP ",Fore.WHITE+Back.BLACK+33*"=")

#---------------initiating--------------
cart={}
items={
    "red pen":5,
    "blue pen":5,
    "white book":25,
    "rule book":30,
    "long scale":10,
    "short scale":5,
    "eraser":5,
    "sharpner":4,
    "pencil":7,
    "black pen":5

}


s='''
======================================
    S.NO    ITEMS          COST
======================================
------------------------------------
    1.      RED PEN         5
------------------------------------
    2.      BLUE PEN        5
------------------------------------
    3.      WHITE BOOK      25
------------------------------------
    4.      RULE BOOK       30
------------------------------------
    5.      LONG SCALE      10
------------------------------------
    6.      SHORT SCALE      5
------------------------------------
    7.      ERASER           5
------------------------------------
    8.      SHARPNER         4
------------------------------------
    9.      PENCIL           7
------------------------------------
    10.     BLACK PEN        5
------------------------------------
=================***================= '''

#----------------------INPUT---------------------

print(s)


#--------------excepting value error--------------
while True:
    item=input("enter the item name ( NO )to exit ) : ".upper()).lower()
    if item.lower()=="no":
        print(Fore.WHITE+Back.RED+"  THANK YOU FOR VISITING..😊 😊  ")
        break
    if item.lower() in items:
        print(f"ITEM : {item}")
    else:
        print(Fore.WHITE+Back.RED+"ENTER CORRECT ITEM NAME..❌")
        continue
    try:
        quantity=int(input(f"enter the {item} quantity = "))
        if item in items:
            total_cost=items[item]*quantity
            print(f"{item} : {total_cost}")
        if item in cart:
            cart[item]+=quantity
        else:
            cart[item]=quantity
    except ValueError:
        print(Fore.WHITE+Back.RED+"ENTER DIGITS ONLY.......").lower()

#-------------------- bill generation ----------------------

    ask=input("SHALL WE CONTINUE (Y/N) :").lower()
    if ask=="y":
        continue
    else:
        print(23*"= ")
        print(f"Date & Time: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        print(55*"=")
        print(Fore.RED+"SNO. "+3*" "+"ITEM"+6*" "+"COST"+6*" "+"ITEM X COST")
        print(55*'=')
        total_amount=0
        for idx,(itm,qty) in enumerate (cart.items(),start=1):
            price = items[itm]
            total_cost = price * qty
            total_amount += total_cost
            print(f"{idx:<2} {itm:<15} {qty:<12} {total_cost}")
        print(55*"=")
        print(Fore.RED+f"TOTAL AMOUNT ={total_amount}")
        print(55*"=")
  

    

    

