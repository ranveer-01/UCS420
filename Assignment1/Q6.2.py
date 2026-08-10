n = int(input("Enter a number: "))
def add(n):
    sum = 0
    for i in range(2, n + 1):
        is_prime = True
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
        if is_prime:
            sum = sum + i
    return sum
print("The sum of prime numbers ", "is:", add(n))
 