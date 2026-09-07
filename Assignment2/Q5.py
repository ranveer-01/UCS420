nm = input("Enter your name: ")
r = input("Enter your 10-digit roll number: ").strip()
while len(r) != 10 or not r.isdigit():
    r = input("Enter a valid 10-digit roll number: ").strip()

br = input("Enter your branch: ")
age = int(input("Enter your age: "))
cg = float(input("Enter your CGPA: "))
city = input("Enter your home city: ")

d = {
    "name": nm,
    "roll_no": r,
    "branch": br,
    "age": age,
    "city": city
}

d["location"] = d.pop("city")
d["cgpa"] = cg
d["age"] += 1

p = d.copy()
q = d.copy()

z = p.pop("branch")
del q["branch"]

print("After pop:", p)
print("Popped value:", z)
print("After del:", q)
print("pop() removes and returns the value, while del removes the key without returning it.")

for k, v in d.items():
    print(k, "→", v)

if "email" in d:
    print("Email:", d["email"])
else:
    print("Email is not available.")

fd = {
    "name": "Aarav",
    "roll_no": "2400000000",
    "branch": "CSE",
    "age": 20,
    "city": "Delhi"
}

md = {**d, **fd}
print("Merged dictionary:", md)
print("When both dictionaries have the same key, the value from the second dictionary wins.")

st = {k: v for k, v in d.items() if isinstance(v, str)}
print("String values only:", st)
