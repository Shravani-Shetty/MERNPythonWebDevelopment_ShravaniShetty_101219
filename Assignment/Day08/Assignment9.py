print("Q1.")

num1= int(input("Enter the First number"))
num2= int(input("Enter the Second number"))

sum = num1 + num2
print (f"Sum : {sum}")

print("--------------------------------")

print("Q2.")

num = int(input("Enter a number"))

if num%2 != 0:
    print("Number is odd")

else:
    print("Number is even")
print("--------------------------------")

print("Q3.")

marks = int(input("Enter the marks "))

if marks >= 75:
    
    print("Distinction")
elif marks >= 60:
    print("First class ")

elif marks >=50:
    print("Second class ")

elif marks >= 35:
    print("Pass ")
else:
    print("Fail")

print("--------------------------------")

print("Q4.")

def calculator(a,b):
    add=a+b
    print(f"addition is : {add}")
    print("--------------------------------")

    sub=a-b
    print(f"substraction is : {sub}")
    print("--------------------------------")

    mul=a*b
    print(f"multiplication is : {mul}")
    print("--------------------------------")

    div=a/b
    print(f"divion is : {div}")
    print("--------------------------------")

calculator(10,20)


print("Q5.")

square = lambda n: n * n
print(f"Square = {square(10)}")

print("--------------------------------")