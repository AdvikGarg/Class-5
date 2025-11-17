Cp=int(input("Enter the cost price: "))
Sp=int(input("Enter the selling price: "))

if Sp>Cp:
    profit=Sp-Cp
    print("The profit is ", profit,"rs.")
else:
    loss=Cp-Sp
    print("The Loss is ", loss,"rs.")      