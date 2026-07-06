ANS=0
def add(a,b):
    return a + b
def sub(a,b):
    return a - b
def mul(a,b):
    return a * b
def div(a,b):
    return a / b 

while True:
    print("1.Add")
    print("2.Sub")
    print("3.Mul")
    print("4.Div")
    print("5.Show ANS")
    print("6.Clear ANS")
    print("7.Exit")

    ch = int(input("Enter Choice: "))

    if ch == 7:
        print("exit")
        break

    elif ch == 5:
        print("ANS =", ANS)

    elif ch == 6:
        ANS = 0
        print("ANS Cleared")

    elif ch in [1, 2, 3, 4]:
        c = int(input("1.New Number\n2.Use ANS\nEnter: "))
        if c == 1:
            a = float(input("Enter First Number: "))
        else:
            a = ANS

        c = int(input("1.New Number\n2.Use ANS\nEnter: "))
        if c == 1:
            b = float(input("Enter Second Number: "))
        else:
            b = ANS

        if ch == 1:
            ANS = add(a, b)
        elif ch == 2:
            ANS = sub(a, b)
        elif ch == 3:
            ANS = mul(a, b)
        elif ch == 4:
            ANS = div(a, b)

        print("Result =", ANS)

    else:
        print("Invalid Choice")

