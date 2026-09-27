# Diffie-Hellman Key Exchange + Caesar Cipher

g = int(input("Enter the g value: "))
n = int(input("Enter the n value: "))

a = int(input("Enter a random natural number a: "))
b = int(input("Enter a random natural number b: "))

A = (g ** a) % n
B = (g ** b) % n

print("Alice Public Key:", A)
print("Bob Public Key:", B)

K1 = (B ** a) % n
K2 = (A ** b) % n

print("Alice Shared Key K1:", K1)
print("Bob Shared Key K2:", K2)

if K1 == K2:
    print("Shared Key is:", K1)

    key = K1
    message = input("Enter message: ")

    # Encryption
    encrypted = ""

    for ch in message:
        if ch.isalpha():
            if ch.isupper():
                encrypted += chr(
                    (ord(ch) - ord('A') + key) % 26 + ord('A')
                )
            else:
                encrypted += chr(
                    (ord(ch) - ord('a') + key) % 26 + ord('a')
                )
        else:
            encrypted += ch

    print("Encrypted Message:", encrypted)

    # Decryption
    decrypted = ""

    for ch in encrypted:
        if ch.isalpha():
            if ch.isupper():
                decrypted += chr(
                    (ord(ch) - ord('A') - key) % 26 + ord('A')
                )
            else:
                decrypted += chr(
                    (ord(ch) - ord('a') - key) % 26 + ord('a')
                )
        else:
            decrypted += ch

    print("Decrypted Message:", decrypted)

else:
    print("Keys are not equal")