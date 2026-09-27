def encrypt(text):
    key = 4

    # Remove spaces
    text = text.replace(" ", "")

    # Add padding
    while len(text) % key != 0:
        text += "X"

    # Write text row by row
    matrix = []

    for i in range(0, len(text), key):
        matrix.append(text[i:i + key])

    # Read column by column
    encrypted = ""

    for col in range(key):
        for row in matrix:
            encrypted += row[col]

    return encrypted


def decrypt(cipher):
    key = 4

    rows = len(cipher) // key
    matrix = []

    for row in range(rows):
        matrix.append([""] * key)

    position = 0

    # Put cipher text column by column
    for col in range(key):
        for row in range(rows):
            matrix[row][col] = cipher[position]
            position += 1

    # Read row by row
    decrypted = ""

    for row in matrix:
        for col in range(key):
            decrypted += row[col]

    # Remove extra X
    decrypted = decrypted.rstrip("X")

    return decrypted


print("COLUMNAR TRANSPOSITION CIPHER")
print("Key = 1 2 3 4")

text = input("Enter the text: ")

encrypted_text = encrypt(text)
print("Encrypted text:", encrypted_text)

decrypted_text = decrypt(encrypted_text)
print("Decrypted text:", decrypted_text)