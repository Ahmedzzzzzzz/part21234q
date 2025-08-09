def fac(n):
    if n == 1 or n == 0:
        return 1
    return n * fac(n - 1)

def print1to10(n):
    if n > 10:
        return
    print(n)
    print1to10(n + 1)

n = int(input("Enter a number for factorial: "))
print("Factorial is:", fac(n))

print("\nPrinting numbers from given input to 10:")
start = int(input("Enter a starting number (<=10): "))
print1to10(start)
