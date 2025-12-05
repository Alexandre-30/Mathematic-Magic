Num= int(input("Enter a number: "))
Digits=len(str(Num))
Results = 0
Temp = Num
while Temp > 0:
    Digit= Temp % 10
    Results += Digit**Digits
    Temp//= 10

if Num == Results:
    print(Num,"Is an Armstrong Number")
else:
    print(Num,"Is not an Armstrong number")