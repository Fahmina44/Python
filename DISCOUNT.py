age =int(input("Enter your age:"))
member = input("Are you a member?(yes /no):")
date = input("Enter your date(lower case):")

discount= 0 # Initialize discount

if age<18 or age>65:# Check age based discount
    discount+=20
elif 18>= age and age<=65:
    discount+= 10

if member=="yes":# Check membership-based discount
    discount+=10
elif member =="no":
    discount+=0

if date in ["saturday","sunday"]:# Check day of the week-based discount
    discount+=5


print("Today's discount:",discount) #output the result















