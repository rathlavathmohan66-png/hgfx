#calculator project
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
operator=input("enter the operator(+, -, *, /:")

if operator=="+":
    print("result=", a+b)
elif operator=="-":
    print("result=", a-b)
elif operator=="*":
    print("result=". a*b)
elif operator=="/":
    print("result=", a/b)

else:
    print("invalid operator:")

