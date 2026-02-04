# a=5
# b=2.5
# c=a+b
# print(c)
# print(type(c))
# a=5.3
# b=2
# c=a+b
# print(c)
# print(type(c))
# a=5
# b=2+3j
# c=a+b
# print(c)
# print(type(c))
# a=5
# b=2+5j
# c=a*b
# print(c)
# print(type(c))
# a=10/2
# print(a)
# print(type(a))
# d=2.2
# e=-5
# f=d*e
# print(f)
# print(type(f))
# a=1
# b=False
# c=a+b
# print(c)
# print(type(c))
# a=55
# b=True
# c=a+b
# print(c)
# print(type(c))
# a=33
# b=False
# z=True
# c=a*b
# f=a*z
# g=a/z
# print(c)
# print(type(c)) 
# print(f)
# print(type(f))
# print(g)
# print(type(g))
# h=5+10j
# i=True
# j=False
# k=h*i
# l=h*j
# m=h/i
# o=h+ i
# p=h + j
# print(k)
# print(type(k))
# print(l)
# print(type(l))
# print(m)
# print(type(m))
# print(o)
# print(type(o))
# print(p)
# print(type(p))
# a=5+"5"
# print(type(a))
# print(a)
# a="4"
# b=6
# c=int(a)+b
# d=a+str(b)
# print(d)
# print(type(d))
# print(c)
# print(type(c))
# e="hi"
# f=int(e)+b
# print(f)
# print(type(f))
# a=5*"5"
# print(a)
# print(type(a))
# print(5*"6")
# a="a"*3
# print(a)
# print(type(a))
# a="10.3"
# b=-2
# c="hello"
# d="Bye"
# e="Error"
# f=24
# g=2+3j
# h="-1+(-2)"
# print(a*b)
# print(type(a*b))
# print(c+d)
# print(type(c+d))
# print(c*d)
# print(type(c*d))
# print(e+f)
# print(type(e+f))
# print(e*f)
# print(type(e*f))
# print(g+f)
# print(type(g+f))
# print(g+h)
# print(type(g+h))
# print(g*h)
# print(type(g*h))
# a=22
# b='hi'
# c="hello"
# print(str(a)+c)
# print(type(str(a)+c))
# print(b+c)
# print(type(b+c))
# print("age",a)
# print("age"+str(a))
# print(type("age"+str(a)))
# print(bool(0))
# print(bool(1))
# print(bool(5))
# print(bool(-5))
# print(bool(""))
# print(bool("hi"))
# print(bool(" "))
# print(bool([]))
# print(bool([1,2,3]))
# print(bool(()))
# print(bool((1,2)))
# print(bool({}))
# print(bool({'a':1}))
# a=input("Enter your name:")
# if a.isalpha():
#  print("Name entered successfully")
# else:
#  print("Invalid name")
# a=input("Enter your name:")
# if a:
#  print("Name entered successfully")
# else:
#  print("Invalid name")
# a=input("Enter your name:")
# if bool(a.strip()) and a.strip().isalpha() :
#  print("Name entered successfully")
# else:
#  print("Invalid name")
# age=int(input("Enter your age:"))
# if age>=18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

# if age>18:
#     print("You are eligible to vote")
# elif age==18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

# Name=input("Enter your name:")
# if Name and Name.strip()!="":
#     print("Hello",Name)
# else:
#     print("Invalid Name")  
mark=int(input("Enter your mark:"))
if mark<0 or mark>100:
    print("Invalid mark(Enter mark between 0 to 100)")
elif mark>=90:
    print("Grade A")
elif mark>=70:
    print("Grade B")
elif mark>=50:
    print("Grade C")
elif mark>=35:
    print("Grade D")
else:
    print("Grade F")
