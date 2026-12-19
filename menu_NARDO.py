import os


def ans():
    input("\nPress Enter to continue...")


name = input("What is your name?  ")
os.system("cls")
print(f"Hello {name}! \nWhat do you want or need for today?\n")


def act1():
    print("Joseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nJoseph A. Nardo\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology\nBachelor of Science in Information Technology")



def act2():
    # This is my first time here
    print("Hello my friends")
    print("Sup my Friends")


def act3():
    # integer variable
    myAges = 18
    people = 24
    year = 2026

    # float variable
    myWeight = 50.6
    price = 61.3
    kilometer = 32.56

    # string variable
    myAddress = "prk. sariling atin"
    user_name = "johnmarkmendoza_33"
    gmail = "gandanan233@gmail.com"

    # boolean variable
    isYounges = True
    isJoker = False
    isGood = False

    _ = (myWeight, kilometer, user_name, gmail, isYounges, isJoker, isGood)
    print("My Name is ", user_name)
    print("My Age is ", myAges, "years old")
    print("my Address is ", myAddress)
    print("Year now is ", year)
    print("Price of fish ", price)
    print("population ", people)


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

    total_sum = a + b
    dir = a - b
    mk = a * b
    dk = a // b
    de = a / b
    ed = a ** b
    op = a % b

    print("The sum of ", a, "plus ", b, "is ", total_sum)
    print("The sum of ", a, "minus ", b, "is ", dir)
    print("The sum of ", a, "times ", b, "is ", mk)
    print("The sum of ", a, "round down ", b, "is ", dk)
    print("The sum of ", a, "divide ", b, "is ", de)
    print("The sum of ", a, "exponents ", b, "is ", ed)
    print("The sum of ", a, "modulus ", b, "is ", op)

    print("Money to Deposit --> ", money)


def act6():
    user_name = input("What is your name ? --> ")
    print("Hi, ", user_name, ", how are your doing ? ")


def act7():
    total = 0

    n1 = eval(input("Enter a number --> "))
    total = total + n1

    # repeat input 10x, explore other assignment
    # operator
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
    hobbies = " "  # blank string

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

    print(x > y)
    print(x < y)
    print(x >= y)
    print(x <= y)
    print(x == y)
    print(text1 == text2)
    print(text1 != text2)


def act10():
    a = 10
    b = 6
    c = 4

    print(a > b or c < a)
    print(a > b or c < a and c == a)
    print(c < a or c == b)
    print(c == a)
    print(not (a > b or c < a and c == b))


def act11():
    username = "user1"
    password = "araykopo23"

    u = input("input Username ---> ")
    p = input("input Password ---> ")

    if username == u and p == password:
        print("ACCESS GRANTED")
    else:
        print("ACCESS DENIED")


def act12():
    import getpass

    username = "user1"
    password = "araykopo23"

    u = input("input Username ---> ")
    p = getpass.getpass("input Password ---> ")

    if username == u and p == password:
        print("ACCESS GRANTED")
    else:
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


def act14():
    age = int(input("Enter your Age --->  "))
    is_employed = input("Are you currently employed? (True/False) --->  ").strip().lower() == "true"
    credit_score = int(input("What is your credit score? --->  "))
    annual_income = float(input("What is your annual income? --->  "))
    has_collateral = input("Do you have collateral? (True/False) --->  ").strip().lower() == "true"

    if age >= 21 and is_employed:
        print("You are success to criteria")
        if credit_score >= 750:
            print("You have a high credit score!")
            if annual_income >= 100000:
                base_rate = 4.5
                print("You have a high salary and high credit score, your interest is", base_rate)
            else:
                base_rate = 5.0
                print("You have a high salary and high credit score, your interest is", base_rate)
        elif credit_score >= 600 and credit_score < 750:
            if has_collateral:
                base_rate = 7.0
                print("You have a high salary and high credit score, your interest is", base_rate)
            elif annual_income <= 40000:
                print("Low salary with fair credit score")
                base_rate = 9.5
                print("You have a low salary and fair credit score, your interest is ", base_rate)
            else:
                print("You have a fair credit score with no collateral")
                base_rate = 8.0
                print("You have a low salary and fair credit score, your interest is", base_rate)
        elif credit_score < 600:
            print("Rejected: Credit score too low!")
        else:
            print("Failed")
    else:
        print("Rejected: Fails baseline criteria")


def act15():
    for bilang in range(6):
        print("basketball tayo ")
        player_name = input("tara lalaro")
        print("tara", player_name)


def act16():
    for bilang in range(11, 0, -1):
        print(bilang, "-gwapo mo nards")


def act17():
    for d in range(0, 11, 1):
        print(d, end=", *=")
    print()


def act18():
    for x in range(16, 0, -1):
        for y in range(0, 15, 1):
            print(y, end=" ")
        print("- yes sir")
        print(x, sep=" ")


def act19():
    for x in range(1, 19):
        for y in range(1, x):
            print("*", end=" ")
        print("-", x)


def act20():
    from getpass import getpass

    u = "asas2a1"
    p = "1234"

    isLogin = False
    while not isLogin:
        user = input("Enter your username --->  ")
        password = getpass("Enter your password --->  ")
        if user == u and password == p:
            print("Login successful!")
            isLogin = True
        else:
            print("Invalid username or password.Please try again.")
            isLogin = False


def act21():
    total_sum = 0

    back = True
    while back:
        yes = int(input("Enter a number ---> "))

        if yes == 0:
            print("the loopp is terminated")
            print("the sum of the numbers is ---> ", total_sum)
            break
        else:
            print("continue the loop")
            total_sum += yes
            print("the sum of the numbers is ---> ", total_sum)
            continue


def act22():
    fruit_basket = ["sampalok", "atis", "rambutan", "mansanas"]
    print(fruit_basket)

    # list function
    fruit_basket.append("chico")
    fruit_basket.append("singkamas")
    fruit_basket.append("rambutan")
    fruit_basket.append("santol")
    fruit_basket.append("orange")
    print(fruit_basket)
    fruit_basket.insert(1, "pili")
    print(fruit_basket)

    fruit_basket.pop(0)
    print(fruit_basket)
    fruit_basket.remove("orange")
    print(fruit_basket)


def act23():
    shonen = []
    korean = []
    isekai = []
    adventure = []
    fantasy = []

    while True:
        ans_watch = input("Do you watch or read any anime ---? yes /  no ").lower()

        if ans_watch == "yes":
            print("what kind of anime do you watch or read ")
            print("1 - shonen \n2-korean\n3-isekai\n4-adventure\n5-fantasy")

            choice = int(input("Input --> "))

            if choice == 1:
                print("SHONEN")
                title = input("please input the title of ANIME --> ")
                shonen.append(title)
                print(title)
                print(shonen)
                con = input("Do you wish to continue yes / no ").lower()
                if con == "yes":
                    continue
                else:
                    break
            elif choice == 2:
                print("KOREAN")
                title = input("please input the title of ANIME --> ")
                korean.append(title)
                print(title)
                print(korean)
            elif choice == 3:
                print("ISEKAI")
                title = input("please input the title of ANIME --> ")
                isekai.append(title)
                print(title)
                print(isekai)
            elif choice == 4:
                print("ADVENTURE")
                title = input("please input the title of ANIME --> ")
                adventure.append(title)
                print(title)
                print(adventure)
            elif choice == 5:
                print("FANTASY")
                title = input("please input the title of ANIME --> ")
                fantasy.append(title)
                print(title)
                print(fantasy)
            else:
                print("INVALID choice")
        else:
            break


def act24():
    route = ["Terminal", "Perez park", "Pacific mall"]
    passenger = []
    SEATS = 6
    FARE = 13
    total = 0

    while True:
        print()
        print("Sakay:", passenger)
        print(len(passenger), "of", SEATS, "seats")
        print("1 Sakay 2 priority seat 4 para po!")
        print("4 baba sa pinto 5 nana sa harap")
        print("6 seat check 7 balikan 8 exit")
        choice = input("choice")

        if choice == "1":
            if len(passenger) == SEATS:
                print("Puno na!")
            else:
                p_name = input("Name")
                passenger.append(p_name)
                total = total + FARE
                print(p_name, "boarded at the back")
        elif choice == "2":
            if len(passenger) == SEATS:
                print("Puno na!")
            else:
                p_name = input("Name")
                passenger.insert(0, p_name)
                total = total + FARE
                print(p_name, "took the priority seat")
        elif choice == "3":
            p_name = input("who is getting off?")
            if p_name in passenger:
                passenger.remove(p_name)
                print(p_name, "got off. Ingat!")
            else:
                print(p_name, "is not on this jeep")
        elif choice == "4":
            if len(passenger) == 0:
                print("The jeep is empy")
            else:
                left = passenger.pop()
                print(left, "got off at the door")
        elif choice == "5":
            if len(passenger) == 0:
                print("The jeep is empy")
            else:
                front = passenger.pop(0)
                print(front, "got off at the door")
        elif choice == "6":
            for i in range(len(passenger)):
                print("Seat", i + 1, passenger[i])
        elif choice == "7":
            route.reverse()
            print("route", route)
        elif choice == "8":
            print("Total fare today", total)
            break
        else:
            print("Invalid choice")


def taga_triangle(number):
    for x in range(number, 0, -1):
        for y in range(1, x + 1):
            print("*", end=" ")
        print()


def add_sum(x, y):
    return x + y


def box(size):
    for x in range(size + 1):
        for y in range(size + 1):
            if y == 0 or x == 0 or x == size - 1 or y == size - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


def my_factioral(number):
    fact = 1
    for x in range(number, 0, -1):
        fact *= x
    return fact


def act25():
    box(2)
    box(4)
    print(my_factioral(3))
    taga_triangle(12)
    taga_triangle(6)
    taga_triangle(15)
    print(add_sum(23, 2))
    print(add_sum(16, 3) * 12)


def act26():
    while True:
        print("MINI MENU")
        print("SELECT AN OPTION")
        print("1 - Triangle")
        print("2 - Sum")
        print("3 - box")
        print("4 - factorial")
        print("5 - Exit")
        choose = int(input("Which option to go --->  "))

        if choose == 1:
            os.system("cls")
            print("taga_triangle")
            size = int(input("size ng triangle"))
            taga_triangle(size)
            continue
        elif choose == 2:
            os.system("cls")
            print("SIMPLE SUMMATION")
            num1 = int(input("number 1 -- > "))
            num2 = int(input("number 2 ---> "))
            print(f"the sum of {num1} and {num2} is {add_sum(num1, num2)}")
            continue
        elif choose == 3:
            os.system("cls")
            print("BOX")
            size = int(input("SIZE NG BOX"))
            box(size)
            continue
        elif choose == 4:
            os.system("cls")
            print("FACTORIAL")
            num = int(input("INTPUT ANY NUMBER --> "))
            print(f"The factorial of {num} is {my_factioral(num)}")
            continue
        elif choose == 5:
            print("SYSTEM EXIT")
            break
        else:
            print("INVALID CHOICE")
            continue


def code_c1():
    star_name = "\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t\t"
    sir = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*\t\t\t\t"
    rovic = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*\t"
    jet = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t*\t\t\t"
    shesh = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t*\t\t\tHi, my name is\t\t\t\t*\t\t\t\t"
    wow = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t\t*\t\t    Nardo\t\t\t*\t\t\t\t"
    fd = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*\t"
    fgdf = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*\t\t\t\t"
    gf = "\t\n\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*\t\t"

    print(star_name, sir, rovic, jet, shesh, wow, fd, fgdf, gf)


def code_c2():
    money = 2345

    print("Money to Deposit -->", money)

    rovic = money // 1000
    jet = money % 1000 // 500
    marbert = money % 500 // 200
    nards = money % 200 // 100
    alden = money % 100 // 50
    jl = money % 50 // 20
    joshua = money % 20 // 10
    piolo = money % 10 // 5
    jerico = money % 5 // 1

    print("1000 =", rovic)
    print("500 =", jet)
    print("200 =", marbert)
    print("100 =", nards)
    print("50 =", alden)
    print("20 =", jl)
    print("10 =", joshua)
    print("5 =", piolo)
    print("1 =", jerico)


def code_c3():
    sender = input("sender name ---> ")
    item = input("what kind of items ---> ")
    _ = input("it is fragile (if is not press enter) --->")
    weight = float(input("what is weight? (kg) --->"))
    distance = float(input("how far in warehouse (km) --->"))
    is_express = input("it is express (press enter if not) --->").strip().lower() == "true"
    is_international = input("international (press enter if not) --->").strip().lower() == "true"

    base_cost = (weight * 2.5) + (distance * 0.15)

    if weight <= 2 and distance <= 100 and not is_express and not is_international:
        print("Free shipping")
        Total = 0
    elif is_international and is_express:
        print("Parcel express to international applied")
        Total = (base_cost * 1.4) + 50
    elif is_express or (is_international and weight > 25):
        print("Parcel is express or heavy international applied")
        Total = (base_cost * 1.20) + 25
    elif weight > 25 or distance > 1000:
        print("Oversize applied")
        Total = base_cost + 30
    else:
        print("standard rate is applied")
        Total = base_cost

    print("Name of sender : ", sender)
    print("Name of item : ", item)
    print("Over all Total : peso ", Total)


def code_c4():
    for x in range(11, 0, -1):
        for y in range(1, x):
            print("*", end=" ")
        print()
    for x in range(1, 6):
        for y in range(1, x + 1):
            print(x, end=" ")
        print()


def code_c5():
    for x in range(5):
        for y in range(5):
            if x + y == 4 or x == y:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


def code_c6():
    sale = 1

    for x in range(6):
        for y in range(x + 1):
            print(sale, end=" ")
            sale += 1
        print()


def code_c7():
    size = int(input("Size of diamond ---> "))
    for x in range(1, size + 1):
        for y in range(size - x):
            print(" ", end="")
        for z in range(2 * x - 1):
            print("*", end="")
        print()
        if x == size:
            for a in range(size - 1, 0, -1):
                for b in range(size - a):
                    print(" ", end="")
                for c in range(2 * a - 1):
                    print("*", end="")
                print()


# --- OPERATORS: ARITHMETIC, ASSIGNMENT, COMPARISON ---
def op_arithmetic():
    print("ARITHMETIC OPERATORS")
    print("HOW TO USE: +, -, *, /, //, **, %")
    a, b = 12, 5
    print("a =", a, ", b =", b)
    print("Addition (a + b):", a + b)
    print("Subtraction (a - b):", a - b)
    print("Multiplication (a * b):", a * b)
    print("Division (a / b):", a / b)
    print("Floor Division (a // b):", a // b)
    print("Exponent (a ** b):", a ** b)
    print("Modulus (a % b):", a % b)


def op_assignment():
    print("ASSIGNMENT OPERATORS")
    print("HOW TO USE: =, +=, -=, *=, /=, //=, **=, %=")
    x = 10
    print("Start x =", x)
    x += 5
    print("x += 5 ->", x)
    x -= 3
    print("x -= 3 ->", x)
    x *= 2
    print("x *= 2 ->", x)
    x /= 4
    print("x /= 4 ->", x)
    x //= 2
    print("x //= 2 ->", x)
    x **= 3
    print("x **= 3 ->", x)
    x %= 5
    print("x %= 5 ->", x)


def op_comparison():
    print("COMPARISON OPERATORS")
    print("HOW TO USE: ==, !=, >, <, >=, <=")
    x, y = 8, 10
    print("x =", x, ", y =", y)
    print("x == y:", x == y)
    print("x != y:", x != y)
    print("x > y :", x > y)
    print("x < y :", x < y)
    print("x >= y:", x >= y)
    print("x <= y:", x <= y)


def operators_menu():
    while True:
        os.system("cls")
        print("OPERATORS MENU")
        print("ARITHMETIC OPERATORS [1]")
        print("ASSIGNMENT OPERATORS [2]")
        print("COMPARISON OPERATORS [3]")
        print("----EXIT---- [0]")
        ch = int(input("Please Enter Your Choice:  "))
        if ch == 1:
            os.system("cls")
            op_arithmetic()
            ans()
        elif ch == 2:
            os.system("cls")
            op_assignment()
            ans()
        elif ch == 3:
            os.system("cls")
            op_comparison()
            ans()
        elif ch == 0:
            break
        else:
            print("INVALID OPTION")
            ans()


# --- LOOPS: WHILE, FOR, NESTED ---
def loop_while():
    print("WHILE LOOP")
    print("HOW TO USE:")
    print("count = 1\nwhile count <= 3:\n    print(count)\n    count += 1")
    print("\nOUTPUT:")
    count = 1
    while count <= 3:
        print("Count:", count)
        count += 1


def loop_for():
    print("FOR LOOP")
    print("HOW TO USE:")
    print("for i in range(1, 4):\n    print(i)")
    print("\nOUTPUT:")
    for i in range(1, 4):
        print("Item:", i)


def loop_nested():
    print("NESTED LOOP")
    print("HOW TO USE:")
    print("for r in range(3):\n    for c in range(3):\n        print('*', end=' ')\n    print()")
    print("\nOUTPUT:")
    for r in range(3):
        for c in range(3):
            print("*", end=" ")
        print()


def loops_menu():
    while True:
        os.system("cls")
        print("LOOPS MENU")
        print("WHILE LOOP [1]")
        print("FOR LOOP [2]")
        print("NESTED LOOP [3]")
        print("----EXIT---- [0]")
        ch = int(input("Please Enter Your Choice:  "))
        if ch == 1:
            os.system("cls")
            loop_while()
            ans()
        elif ch == 2:
            os.system("cls")
            loop_for()
            ans()
        elif ch == 3:
            os.system("cls")
            loop_nested()
            ans()
        elif ch == 0:
            break
        else:
            print("INVALID OPTION")
            ans()


# --- CONDITIONALS, LISTS, FUNCTIONS, VARIABLES ---
def conditional_guide():
    print("CONDITIONAL STATEMENTS (if / elif / else)")
    print("HOW TO USE:")
    print("score = 85\nif score >= 90:\n    print('A')\nelif score >= 75:\n    print('Passed')\nelse:\n    print('Failed')")
    print("\nOUTPUT:")
    score = 85
    if score >= 90:
        print("A")
    elif score >= 75:
        print("Passed")
    else:
        print("Failed")


def list_guide():
    print("LISTS")
    print("HOW TO USE:")
    print("fruits = ['apple', 'banana']\nfruits.append('mango')\nprint(fruits)")
    print("\nOUTPUT:")
    fruits = ["apple", "banana"]
    fruits.append("mango")
    print("List:", fruits)
    print("First item:", fruits[0])


def function_guide():
    print("FUNCTIONS")
    print("HOW TO USE:")
    print("def greet(person):\n    return f'Hello, {person}!'\nprint(greet('Nardo'))")
    print("\nOUTPUT:")

    def greet(person):
        return f"Hello, {person}!"

    print(greet("Nardo"))


def variables_guide():
    print("VARIABLES & DATA TYPES")
    print("HOW TO USE: int, float, str, bool")
    print("\nOUTPUT:")
    age = 18
    gpa = 1.75
    course = "BSIT"
    active = True
    print("int:", age, "| float:", gpa, "| str:", course, "| bool:", active)


# For the Activities
def activities():
    while True:
        os.system("cls")
        print("SELECT FROM THE FOLLOWING ACTIVITIES:")
        print("ACTIVITY 1 [1]")
        print("ACTIVITY 2 [2]")
        print("ACTIVITY 3 [3]")
        print("ACTIVITY 4 [4]")
        print("ACTIVITY 5 [5]")
        print("ACTIVITY 6 [6]")
        print("ACTIVITY 7 [7]")
        print("ACTIVITY 8 [8]")
        print("ACTIVITY 9 [9]")
        print("ACTIVITY 10 [10]")
        print("ACTIVITY 11 [11]")
        print("ACTIVITY 12 [12]")
        print("ACTIVITY 13 [13]")
        print("ACTIVITY 14 [14]")
        print("ACTIVITY 15 [15]")
        print("ACTIVITY 16 [16]")
        print("ACTIVITY 17 [17]")
        print("ACTIVITY 18 [18]")
        print("ACTIVITY 19 [19]")
        print("ACTIVITY 20 [20]")
        print("ACTIVITY 21 [21]")
        print("ACTIVITY 22 [22]")
        print("ACTIVITY 23 [23]")
        print("ACTIVITY 24 [24]")
        print("ACTIVITY 25 [25]")
        print("ACTIVITY 26 [26]")
        print("----EXIT---- [0]")

        choice = int(input("Please Enter The Activity Number:  "))

        if choice == 1:
            act1()
        elif choice == 2:
            act2()
        elif choice == 3:
            act3()
        elif choice == 4:
            act4()
        elif choice == 5:
            act5()
        elif choice == 6:
            act6()
        elif choice == 7:
            act7()
        elif choice == 8:
            act8()
        elif choice == 9:
            act9()
        elif choice == 10:
            act10()
        elif choice == 11:
            act11()
        elif choice == 12:
            act12()
        elif choice == 13:
            act13()
        elif choice == 14:
            act14()
        elif choice == 15:
            act15()
        elif choice == 16:
            act16()
        elif choice == 17:
            act17()
        elif choice == 18:
            act18()
        elif choice == 19:
            act19()
        elif choice == 20:
            act20()
        elif choice == 21:
            act21()
        elif choice == 22:
            act22()
        elif choice == 23:
            act23()
        elif choice == 24:
            act24()
        elif choice == 25:
            act25()
        elif choice == 26:
            act26()
        elif choice == 0:
            os.system("cls")
            print("Returning...\n\n")
            break
        else:
            print("INVALID OPTION")
        print("\n\n")
        ans()


# For the code challange
def code_challenge():
    while True:
        os.system("cls")
        print("SELECT FROM THE FOLLOWING CODE_CHALLENGE")
        print("CODE_CHALLENGE 1 [1]")
        print("CODE_CHALLENGE 2 [2]")
        print("CODE_CHALLENGE 3 [3]")
        print("CODE_CHALLENGE 4 [4]")
        print("CODE_CHALLENGE 5 [5]")
        print("CODE_CHALLENGE 6 [6]")
        print("CODE_CHALLENGE 7 [7]")
        print("------EXIT------ [0]")

        choice = int(input("Please Enter Code_Challenge Number:  "))

        if choice == 1:
            code_c1()
        elif choice == 2:
            code_c2()
        elif choice == 3:
            code_c3()
        elif choice == 4:
            code_c4()
        elif choice == 5:
            code_c5()
        elif choice == 6:
            code_c6()
        elif choice == 7:
            code_c7()
        elif choice == 0:
            os.system("cls")
            print("Returning...\n\n")
            break
        else:
            print("INVALID OPTION")
        print("\n\n")
        ans()


def main_menu():
    while True:
        os.system("cls")
        print("MAIN MENU")
        print("ACTIVITIES [1]")
        print("CODE CHALLENGES [2]")
        print("OPERATORS [3]")
        print("LOOPS [4]")
        print("CONDITIONALS [5]")
        print("LISTS [6]")
        print("FUNCTIONS [7]")
        print("VARIABLES [8]")
        print("----EXIT---- [0]")

        choice = int(input("Please Enter Your Choice:  "))

        if choice == 1:
            activities()
        elif choice == 2:
            code_challenge()
        elif choice == 3:
            operators_menu()
        elif choice == 4:
            loops_menu()
        elif choice == 5:
            os.system("cls")
            conditional_guide()
            print("\n\n")
            ans()
        elif choice == 6:
            os.system("cls")
            list_guide()
            print("\n\n")
            ans()
        elif choice == 7:
            os.system("cls")
            function_guide()
            print("\n\n")
            ans()
        elif choice == 8:
            os.system("cls")
            variables_guide()
            print("\n\n")
            ans()
        elif choice == 0:
            os.system("cls")
            print(f"Goodbye, {name}!")
            break
        else:
            print("INVALID OPTION")
            print("\n\n")
            ans()


if __name__ == "__main__":
    main_menu()
