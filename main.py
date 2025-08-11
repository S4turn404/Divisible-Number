num = int(input("Enter a number: "))
num1 = int(input("Enter another number: "))

outcome = num % num1

if outcome > 0:
    print(f'{num} is not divisible by {num1}')
else:
    print(f"{num} is divisible by {num1}.")