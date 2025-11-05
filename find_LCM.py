number1=int(input("enter first number: "))
number2=int(input("enter second number: "))
larger=number1 if number1>number2 else number2
while True:
    if larger%number1==0 and larger%number2==0:
        lcm=larger
        break
    larger+=1
print(f"LCM is {lcm}")