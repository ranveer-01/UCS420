n = int(input("Enter a number: "))
def add(n):
    sum = 0
    for i in range(1,n+1):
        if(i%2==1):
            sum = sum + i
    return sum
print("The sum of odd numbers ", "is:", add(n))