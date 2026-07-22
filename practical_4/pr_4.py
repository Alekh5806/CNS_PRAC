# in this practical, we are going to implement the PlayFair Cipher


# this function will generate the key matrix by checking the key and removing the duplicates and then filling the rest of the matrix with the remaining letters of the alphabet.
def generate_key_matrix(key):
    key = key.upper().replace("J", "I")  # Replace J with I

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    characters = []

    for ch in key:
        if ch not in characters and ch in alphabet:
            characters.append(ch)

    for ch in alphabet:
        if ch not in characters:
            characters.append(ch)

    matrix = []

    for i in range(0 , 25, 5):
        matrix.append(characters[i:i + 5])
    return matrix

def display_matrix(matrix):
    for row in matrix:
        print(" ".join(row))

def prepare_plaintext(text):
    text = "".join(ch for ch in text.upper() if ch.isalpha()).replace("J","I")
    prepared_text = ""
    i = 0

    # now we will implement the while loop for the prepared text to check for the repeated letters and add 'X' in between them and also check for the length of the text if it is odd then we will add 'X' at the end of the text.
    while i < len(text):
        first = text[i]

        # now chech if there is one letter or not 
        if i + 1 < len(text):
            second = text[i + 1]
            if first == second:
                prepared_text += first + 'X'
                i += 1
            else:
                prepared_text += first + second
                i += 2
        else:
            prepared_text += first + 'X'
            i += 1

    return prepared_text

def find_position(matrix, letter):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == letter:
                return row, col

    raise ValueError(f"Letter {letter} not found in the matrix.")


def encrypt(plaintext, key):
    plaintext = prepare_plaintext(plaintext)
    ciphertext = ""

    for i in range(0, len(plaintext), 2):
        first_letter = plaintext[i]
        second_letter = plaintext[i + 1]

        row1, col1 = find_position(key, first_letter)
        row2, col2 = find_position(key, second_letter)

        if row1 == row2:
            ciphertext += key[row1][(col1 + 1) % 5]
            ciphertext += key[row2][(col2 + 1) % 5]
        elif col1 == col2:
            ciphertext += key[(row1 + 1) % 5][col1]
            ciphertext += key[(row2 + 1) % 5][col2]
        else:
            ciphertext += key[row1][col2]
            ciphertext += key[row2][col1]

    return plaintext, ciphertext

def prepare_ciphertext(text):
    text = "".join(ch for ch in text.upper() if ch.isalpha()).replace("J", "I")
    if len(text) % 2 != 0:
        raise ValueError("Ciphertext must contain an even number of letters.")
    return text

def decrypt(ciphertext, matrix):
    ciphertext = prepare_ciphertext(ciphertext)
    plaintext = ""

    for i in range(0, len(ciphertext), 2):
        first_letter = ciphertext[i]
        second_letter = ciphertext[i + 1]

        row1, col1 = find_position(matrix, first_letter)
        row2, col2 = find_position(matrix, second_letter)

        if row1 == row2:
            plaintext += matrix[row1][(col1 - 1) % 5]
            plaintext += matrix[row2][(col2 - 1) % 5]
        elif col1 == col2:
            plaintext += matrix[(row1 - 1) % 5][col1]
            plaintext += matrix[(row2 - 1) % 5][col2]
        else:
            plaintext += matrix[row1][col2]
            plaintext += matrix[row2][col1]

    return plaintext


# Main program

key = input("Enter the key: ")
plaintext = input("Enter the plaintext: ")
matrix = generate_key_matrix(key)
display_matrix(matrix)
prepared_text, encrypted_text = encrypt(plaintext, matrix)
decrypted_text = decrypt(encrypted_text, matrix)
print("\nPrepared Plaintext :", prepared_text)
print("Encrypted Text     :", encrypted_text)
print("Decrypted Text     :", decrypted_text)

