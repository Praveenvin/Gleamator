# print number divisible by 7 between 10 n 100
# for i in range(10,100):
#     if i%7==0:
#         print(i)

#factorial
# a=int(input("Enter a number to find its factorial:"))
# c=1
# for i in range(1,a+1):
#     c*=i
# print("Factorial of", a,"is :",c)

#pattern
# a= int(input("Enter a number:"))
# for i in range (1,a+1):
#     for j in range(i):
#         print(i,end="")
#     print()

# a=5
# for i in range (a+1,-1,-1):
#     if i%2!=0:
#         print(" "*(a-i),"* "*i)

#sum of numbers   
# a=int(input("Enter a Number="))
# a=str(a)
# c=0
# i=0
# while i<len(a):
#     c+=int(a[i])
#     i+=1
# print("The sum of",a,"is :",c)

#Execute until user enter negative number
# i=int(input("Enter a number : "))
# while i>=0:
#     i=int(input("Enter a number : "))

#Python program using try and except to handle invalid input when the user enters a number.
# try:
#     a=input("Enter a string:")
#     if a.isalpha()!=True:
#         raise ValueError()
#     else:
#         print(a)
# except ValueError:
#     print("Enter only characters!!")

#Python program to divide two numbers entered by the user.Handle the following exceptions:Invalid input,Division by zero

# try:
#     a=int(input("Enter number a:"))
#     b=int(input("Enter number b:"))
#     c=a/b
#     print("Division of",a,"/",b,"is :",c)
# except ZeroDivisionError:
#     print(" b value should not be equal to Zero")
# except ValueError:
#     print("Enter only integer")

#Python program that allows a user 3 attempts to enter a correct PIN number.If the PIN is incorrect after 3 attempts, display "Account Locked".
# PIN=1234
# b=0
# while b<3:
#     a=int(input("Enter 4 digit pin :"))
#     if a==PIN:
#         print("You entered CORRECT PIN.")
#         break
#     else:
#         b+=1
#         continue
# if b==3:
#     print("Account Locked!!")



# try:
#     a=int(input("Enter an number :"))
#     if a<0:
#         raise ValueError
#     else:
#         print(a)
# except ValueError:
#     print("Enter only Positive number")
# finally:
#     print("Program Executed")


try:
    a=float(input("How many hours did u sleep : "))
    def emotion_detector():
        if a<5:
            print("Very Angry")
        elif 5<=a<=7:
            print("Chill")
        else:
            print("Feeling Good") 
    emotion_detector()
except ValueError:
    print("Enter only numbers")