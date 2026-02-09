Name=input("Enter your Name:")
Maraital_status=input("Enter your Marital Status(married/unmarried):")
Age=int(input("Enter your Age:"))
Employed_status=input("Enter your Employed Status(employed/unemployed):")
Gender=input("Enter your Gender:")
Location=input("Enter your Location:")
print("Hello! My name is", Name, ". I am a ",Age,"year-old", Gender, "currently living in", Location, ". I am", Maraital_status, "and i am", Employed_status, ". Thank you!")
if Employed_status.lower() == "employed" and Age>=22 and Maraital_status.lower() == "unmarried":
    print("Find a good girlfriend")
if Employed_status.lower()=="unemployed" and Age>=22 and Maraital_status.lower() == "married":
    print("You are unfit for society")