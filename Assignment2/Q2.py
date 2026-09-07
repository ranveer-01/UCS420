r = input("Enter your 10-digit roll number: ").strip()
while len(r) != 10 or not r.isdigit():
    r = input("Enter a valid 10-digit roll number: ").strip()

ds = [int(x) for x in r]
l = [x * 10 for x in ds]
scores = tuple(l[:8])

print("scores =", scores)

hi = max(scores)
lo = min(scores)
print("Highest score:", hi, "Index:", scores.index(hi))
print("Lowest score:", lo, "Count:", scores.count(lo))

rev = list(scores[::-1])
print("Reversed as list:", rev)
print("Tuples cannot be changed in place because they are immutable.")

x = int(input("Enter a score to search: "))
if x in scores:
    print("First occurrence index:", scores.index(x))
else:
    print("Score not present")

try:
    scores[0] = 100
except TypeError as e:
    print("Tuple change error:", e)
    print("Tuples do not allow item assignment, while lists do.")

f, s, *rem = scores
print("First:", f, "Second:", s, "Remaining:", rem)
