a = int(input("Enter a number: "))
flag = 0
if a <= 1:
    flag = 1
if a == 2:
    flag = 0
if a % 2 == 0:
    flag = 1
for i in range (3, int(a ** 0.5) + 1, 2):
    if a % i == 0:
        flag = 1
if flag == 0:
    print("Number is prime")
else:
    print("Number is not prime")