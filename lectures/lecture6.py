# try:
#     num=int(input("Enter an Number ="))
#     print(2/num)
# except ZeroDivisionError:
#     print("Zero division error")
# except ValueError:
#       print("Enetr only numbers")
# finally:
#       print("Division completed")


print("Welcome to Glemator ATM .....")
print("Please Insert Your Card")
balance=3467
try:
    a=int(input("Enter amount you want to Withdraw="))
    pin=int(input("Enter your PIN :"))
    if a<=0:
        print("Please enter withdrawal amount grater than Zero")
    elif a>=balance:
        print("Insufficient Balance")
    else:
        c=balance-a
        print("Balance=",c)
except ValueError as e:
    print("Enter an numerical")
finally:
        print("Transaction Completed")