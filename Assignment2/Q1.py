r = input("Enter your 10-digit roll number: ").strip()
while len(r) != 10 or not r.isdigit():
    r = input("Enter a valid 10-digit roll number: ").strip()

ds = [int(x) for x in r]
l = [x * 10 for x in ds]

print("L =", l)

l.append(50)
print("After append:", l)

l.insert(2, 30)
print("After insert:", l)

l.remove(50)
print("After remove:", l)

l.pop(2)
print("After pop:", l)

l.sort()
print("Ascending:", l)

l.sort(reverse=True)
print("Descending:", l)

print("First three:", l[:3])
print("Last three:", l[-3:])

a = sum(l) / len(l)
g = [x for x in l if x > a]
print("Average:", a)
print("Above average:", g)
