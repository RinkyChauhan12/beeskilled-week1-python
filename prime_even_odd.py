num = int(input("Enter a number: "))

# Even/Odd Check
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Prime Check
if num > 1:
    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime Number")
    else:
        print("Not a Prime Number")
else:
    print("Not a Prime Number")