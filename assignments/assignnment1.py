# This program performs basic arithmetic operations on two numbers input by the user.
# a=int(input("Enter an Number:"))
# b=int(input("Enter an Number:"))

# a=10
# b=5
# print("Addition of ",a,"and",b,"is",a+b)
# print("Subtraction of",a,"and",b,"is:",a-b)  
# print("Multiplication of",a,"and",b,"is:",a*b)
# if b!=0:
#     print("Division of",a,"and",b,"is:",a/b)
# else:
#     print("Division by zero is not found")




#Type of entered number

# a=int(input("Enter an Number:"))
# print("Number=",a)
# print(type(a))




# Checking Your eligible to write exam or not based on attendence and internal marks

# attendence=float(input("Enter your attendance percentage:"))
# marks=float(input("Enter your Internal marks:"))
# if attendence>=75 and marks>=40:
#     print("Well Done...!!! \nGo and write the exam")
# else:
#     if attendence<75 and marks>=40:
#         print("Hard luck !  you hv good internal marks but your attendence is not up to the mark")
#     elif attendence>=75 and marks<40:
#         print("NIce! you have good attendence but thats not enough you want to score atleast 40 marks in internals")
#     else:
#         print("First attend the classes regularly and score atleast 40 marks then come to exam hall")



# data usage level

# a=float(input("Enter how much data you used today(in GB):"))
# if a<1:
#     print("Low data usage \nI think you were busy with otehr works today!")  
# elif a>=1 and a<=5:
#     print("Regular User \nNot Baddd you used data normally....")
# else a>5:
#     print("Heavy User \nOhhhh!!!!!!!!!! This is too much data usage \nI think you hv downloaded a lot of movies or games today and scrolled social media for long time")


# Find the greatest among four numbers
# a=213
# b=55
# c=277
# d=263
# if a>=b and a>=c and a>=d:
#     print("The greatest number is:",a)
# elif b>=c and b>=d:
#     print("The greatest number is:",b) 
# elif c>=d:
#     print("The greatest number is:",c)
# else:
#     print("The greatest number is:",d)


# Print all the multiples of 5 between 15 and 85

# for i in range (15,86):
#     if i%5==0:
#         print(i)


# a="hi"
# print(a[::-1])
# rev=""
# for i in a:
#     rev=i+rev
# print(rev)

# Print the pattern for *

# for i in range (4):
#     print("*"*(i+1))

# a=int(input("Enter number of rows for pattern *:"))
# for i in range (0,a):
#     print("*"*(i+1))




# Print numbers from 1 to n using while loop

# n=int(input("Till how many numbers you want from 1:"))
# i=1
# while i<n+1:
#     print(i)
#     i=i+1



# Check whether a number is palindrome or not

# a=int(input("Enter an Number to check wheather it is palindrom or not:"))
# b=str(a)
# c=reversed(b)
# if list(b)==list(c):
#     print("The number is a palindrom")
# else:
#     print("The number is not a palindrom")



# a=int(input("Enter an Number to check wheather it is palindrom or not:"))
# b=str(a)
# c=len(b)
# i=0
# while i<c:
#     if b[i]==b[c-1-i]:
#         i=i+1
#         if i==c:
#             print("The number is a palindrom")
#     else:
#         print("The number is not a palindrom")
#         break
    
# for i in range (1,5):
#     print(" "*(5-i),"* "*(i))

# for i in range (4,0,-1):
#      print(" "*(5-i),"* "*(i))
# for i in range (1,6):
#     if i%2!=0:
#         print(" "*(5-i),"* "*(i))
    

# for i in range (1,5):
#     print(" "*(5-i),"* "*(i))
# for j in range (3,0,-1):
#     print(" "*(5-j),"* "*(j))

