import os

name = input("What is your name?  ")
os.system('cls')
print(f"Hello {name}! \nWhat do you want or need for today?\n")

def act1():
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo
Joseph A. Nardo

Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology
Bachelor of Science in Information Technology


def act2():
#This is my first time here
print("Hello my friends")
print("Sup my Friends")

def act3():
#integer variable
myAges = 18
people = 24
year = 2026

#float variable
myWeight = 50.6
price = 61.3
kilometer = 32.56

#string variable
myAddress = 'prk. sariling atin'
name = "johnmarkmendoza_33"
gmail = "gandanan233@gmail.com"

#boolean variable
isYounges = True
isJoker = False
isGood = False


print("My Name is ",name)
print("My Age is ",myAges, "years old")
print("my Address is ",myAddress)
print("Year now is ",year)
print("Price of fish ",price)
print("population ",people,)

def act4():
motto = "Dont do to other if \nyou dont want \tto do with you"

print(motto)


def act5():
# + - addition
# - - subtraction
# / - division
# / - multiplication
# // - floor division (round down)
# ** - exponentation (exponents)
# % - modulus

a = 23
b = 34
money = 7546

sum = a + b
dir = a - b 
mk = a * b
dk = a // b 
de = a / b
ed = a ** b
op = a % b
print("The sum of ",a, "plus ",b, "is ", sum)
print("The sum of ",a, "minus ",b, "is ", dir)
print("The sum of ",a, "times ",b, "is ", mk)
print("The sum of ",a, "round down ",b, "is ", dk)
print("The sum of ",a, "divide ",b, "is ", de)
print("The sum of ",a, "exponents ",b, "is ", ed)
print("The sum of ",a, "modulus ",b, "is ", op)

print("Money to Deposit --> ", money)

def act6():
name = input("What is your name ? --> ")
print("Hi, ", name, ", how are your doing ? ")


def act7():
total = 0

n1 = eval(input("Enter a number --> "))
total = total + n1

#repeat input 10x, explore other assignment
#operator
n2 = eval(input("Enter a number --> "))
total = total + n2

n2 = eval(input("Enter a number --> "))
total += n2

n2 = eval(input("Enter a number --> "))
total -= n2

n2 = eval(input("Enter a number --> "))
total *= n2

n2 = eval(input("Enter a number --> "))
total /= n2

n2 = eval(input("Enter a number --> "))
total += n2

n2 = eval(input("Enter a number --> "))
total -= n2

n2 = eval(input("Enter a number --> "))
total *= n2

print("The sum is ", total)

def act8():
hobbies = " " #blank string 

h = input("What are your hobbies --> ")
hobbies += h + ", "

h = input("What are your hobbies --> ")
hobbies += h + ", "

h = input("What are your hobbies --> ")
hobbies += h + ", "

h = input("What are your hobbies --> ")
hobbies += h + ", "

print("So, my hobbies are", hobbies)


def act9():
x = 5
y = 5

text1 = "sample"
text2 = "Sample"

#1
print( x > y )
#2
print( x < y )
#3
print( x >= y )
#4
print( x <= y )
#5
print( x == y )
#6
print( text1 == text2 )
#7
print( text1 != text2 )

def act10():
a = 10 
b = 6
c = 4

print ( a > b or c < a )

print ( a > b or c < a and c == a )
print (c < a or c == b)
print ( c == a )

print ( not ( a > b or c < a and c == b ))

def act11():
username = 'user1'
password = 'araykopo23'

u = input('input Username ---> ')
p = input('input Password ---> ')

if username == u and p == password :
	print("ACCESS GRANTED")
else :
	print("ACCESS DENIED")

def act12():
import getpass

username = 'user1'
password = 'araykopo23'

u = input('input Username ---> ')
p = getpass.getpass('input Password ---> ')

if username == u and p == password :
	print("ACCESS GRANTED")
else :
	print("ACCESS DENIED")

def act13():
age = int(input("input AGE ---> "))

if age >= 1 and age <= 5:
	print("INFANT")
elif age >= 6 and age <= 12:
	print("KID")
elif age >= 13 and age <= 19:
	print("TEENAGER")
elif age >= 20 and age <= 29:
	print("EARLY ADULTHOOD")
elif age >= 30 and age <= 45:
	print("ADULT")
elif age >= 46 and age <= 59:
	print("ADVAENCE ADULTHOOD")
elif age >= 60 and age <= 150:
	print("SENIOR")
else:
	print("INVALID")


