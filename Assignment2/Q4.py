r = input("Enter your 10-digit roll number: ").strip()
while len(r) != 10 or not r.isdigit():
    r = input("Enter a valid 10-digit roll number: ").strip()

ds = [int(x) for x in r]
A = {x * 7 for x in ds[:8]}
B = {x * 9 for x in ds[:8]}

print("A =", A)
print("B =", B)
print("Union:", A.union(B))
print("Intersection:", A.intersection(B))
print("A - B:", A.difference(B))
print("B - A:", B.difference(A))
print("difference() gives one-sided differences, while symmetric_difference() gives values in either set but not both.")
print("Symmetric difference:", A.symmetric_difference(B))
print("A subset of B:", A.issubset(B))
print("B superset of A:", B.issuperset(A))

x = int(input("Enter a value to discard from A: "))
A.discard(x)
print("A after discard:", A)
print("discard() is safer because it does nothing when the value is missing, unlike remove().")
