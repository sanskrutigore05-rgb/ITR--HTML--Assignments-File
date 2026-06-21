#Welcome
print("Welcome")

#Input from user

a=input("Enter your name:")
b=input("Enter your roll_no:")

print("Name:",a)
print("Roll_no:",b)

#Arithmetic Operations

a1=int(input("Enter the first number:"))
b1=int(input("Enter the second number"))
print("Additon:",a1+b1)
print("Substraction:",a1-b1)
print("Multiplication:",a1*b1)
print("Division:",a1/b1)
print("Modulus:",a1%b1)

#Logical operators
print((a1>b1) and (b1<a1))
print((a1<b1) or (b1>a1))
print(not (a1<b1) and (b1>a1))

#Relational operators

print(a1==b1)
print(a1!=b1)
print(a1<b1)
print(a1>b1)
print(a1<=b1)
print(a1>b1)

#Bitwise Operators

print(a1 & b1)  
print(a1 | b1) 

#MemberShip Operators

x = [1, 2, 3]

print(2 in x)      
print(5 not in x)  

#Identity Operators 

print(a1 is b1)      
print(a1 is not b1) 

#square root 
num=int(input("Enter the number:"))
sqrt=num**0.5
print("Sqaure root is:",sqrt)

#swapping of number
a=int(input("Enter number a:"))
b=int(input("Enter number b:"))
a,b=b,a
print("After swapping numbers:","a=",a,"b=",b)

#convert megabyte,gigabyte,terabyte

bits=int(input("Enter the size in  bits:"))
bytes=bits/8
kilobytes=bytes/1024
megabytes=kilobytes/1024
gigabytes=megabytes/1024
terabytes=gigabytes/1024
print("Size in megabytes:",megabytes)
print("Size in gigabytes:",gigabytes)
print("Size in terabytes:",terabytes)

#largest numbers:
a=10
b=30
c=5
if(a>b):
 print("a is greater:",a)
elif(a<c):
   print("c is greater:",c)
else:
   print("b is greater:",b)

#leap year or not
year=int(input("Enter a year:"))
if(year%400==0):
	print("Leap Year")
else:
	print("Not leap year")

#positive ,negative or zero
a=int(input("Enter number:"))
if(a>0):
	print("Number is positive")
elif(a<0):
	print("Number is negative")
else:
	print("Number is zero")

#even or odd
num=int(input("Enter number:"))
if(num%2==0):
	print("Even number")
else:
	print("Odd number")
#factorial
num=int(input("Enter number:"))
fact=1
for i in range (1,n+1):
	fact=fact*i
print("Factorial is:",fact)








