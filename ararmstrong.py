# take input from user
arm = int(input("Enter your number: "))
sum = 0
temp = arm
while temp>0:
    digit = temp%10
    sum += digit**3
    temp//=10
if arm == sum:
    print(arm,"is an armstrong number")
else:
    print(arm,"is not armstrong number")