def add():
    n1=int(input("Enter First Number: "))
    n2=int(input("Enter second Number: "))
    s=n1+n2
    return s
def sub():
    n1=int(input("Enter First Number: "))
    n2=int(input("Enter second Number: "))
    t=n1-n2
    return t
def mul():
    n1=int(input("Enter First Number: "))
    n2=int(input("Enter second Number: "))
    u=n1*n2
    return u
def div():
    n1=int(input("Enter First Number: "))
    n2=int(input("Enter second Number: "))
    v=n1/n2
    return v
def display():
    print("+ for add")
    print("- for sub")
    print("* for mul")
    print("/ for div")
ch='y'
while(ch=='y'or ch=='Y'):
    print("choose option")
    display()
    op=input("enter operator: ")
    if(op=='+'):
        print("Answer =", add())
    elif(op=='-'):
        print("Answer =", sub())
    elif(op=='*'):
        print("Answer =", mul())
    elif(op=='/'):
        print("Answer =", div())
    else:
        print("invalid operator")
    ch=input("do you want to continue: (y/n) ")
    
