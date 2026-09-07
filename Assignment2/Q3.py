import random
from collections import Counter

r = input("Enter your 10-digit roll number: ").strip()
while len(r) != 10 or not r.isdigit():
    r = input("Enter a valid 10-digit roll number: ").strip()

random.seed(int(r))
n = [random.randint(100, 900) for _ in range(100)]

od = [x for x in n if x % 2]
ev = [x for x in n if x % 2 == 0]

def prime(x):
    if x < 2:
        return False
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            return False
    return True

pr = [x for x in n if prime(x)]

c = Counter(n)
m, mc = c.most_common(1)[0]

print("Random list:", n)
print("Odd count:", len(od))
print("Odd numbers:", od)
print("Even count:", len(ev))
print("Even numbers:", ev)
print("Prime count:", len(pr))
print("Prime numbers:", pr)
print("Most frequent number:", m)
print("Frequency:", mc)
