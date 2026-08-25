def encrypt(text):
    even = text[0::2]
    odd = text[1::2]
    return even + odd


def decrypt(cipher):
    n = len(cipher)
    mid = (n + 1) // 2

    even = cipher[:mid]
    odd = cipher[mid:]

    text = ""

    for i in range(mid):
        text += even[i]

        if i < len(odd):
            text += odd[i]

    return text


text = input("Enter Plain Text: ")

encrypted = encrypt(text)
print("Encrypted Text:", encrypted)

decrypted = decrypt(encrypted)
print("Decrypted Text:", decrypted)