a = int(input("Enter number: "))
m = int(input("Enter modulo: "))

r1 = a
r2 = m

s1 = 1
s2 = 0

t1 = 0
t2 = 1

while r2 != 0:
    q = r1 // r2

    r = r1 - q * r2
    r1 = r2
    r2 = r

    s = s1 - q * s2
    s1 = s2
    s2 = s

    t = t1 - q * t2
    t1 = t2
    t2 = t

print("GCD =", r1)
print("s =", s1)
print("t =", t1)

if r1 == 1:
    print("Modular inverse =", s1 % m)
else:
    print("Modular inverse does not exist")