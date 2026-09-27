# this is the practical 6 for performing the hill cipher algorithm for the encryption and decryption 


# Hill Cipher Encryption and Decryption
# 2 x 2 Key Matrix
# A = 0, B = 1, ..., Z = 25


# ---------------------------------------------------------
# Function 1: Convert text into numbers
# Example: "HELP" -> [7, 4, 11, 15]
# ---------------------------------------------------------

def text_to_numbers(text):
    numbers = []

    for ch in text:
        number = ord(ch) - ord('A')
        numbers.append(number)

    return numbers


# ---------------------------------------------------------
# Function 2: Convert numbers back into text
# Example: [7, 4, 11, 15] -> "HELP"
# ---------------------------------------------------------

def numbers_to_text(numbers):
    text = ""

    for number in numbers:
        ch = chr(number + ord('A'))
        text = text + ch

    return text


# ---------------------------------------------------------
# Function 3: Encrypt plaintext
#
# Formula:
# C = K x P mod 26
#
# K = Key matrix
# P = Plaintext block
# C = Ciphertext block
# ---------------------------------------------------------

def encrypt(plaintext, key):

    # Convert plaintext to numbers
    numbers = text_to_numbers(plaintext)

    cipher_numbers = []

    # Process 2 characters at a time
    for i in range(0, len(numbers), 2):

        x = numbers[i]
        y = numbers[i + 1]

        # Matrix multiplication
        c1 = key[0][0] * x + key[0][1] * y
        c2 = key[1][0] * x + key[1][1] * y

        # Modulo 26
        c1 = c1 % 26
        c2 = c2 % 26

        cipher_numbers.append(c1)
        cipher_numbers.append(c2)

    # Convert numbers back to letters
    ciphertext = numbers_to_text(cipher_numbers)

    return ciphertext


# ---------------------------------------------------------
# Function 4: Find modular inverse
#
# We need:
#
# (det * inverse) mod 26 = 1
# ---------------------------------------------------------

def mod_inverse(det):

    det = det % 26

    for i in range(1, 26):

        if (det * i) % 26 == 1:
            return i

    return None


# ---------------------------------------------------------
# Function 5: Find inverse of 2 x 2 key matrix
#
# Key:
#
# | a  b |
# | c  d |
#
# Determinant = ad - bc
#
# Inverse:
#
# determinant_inverse *
#
# |  d  -b |
# | -c   a |
#
# mod 26
# ---------------------------------------------------------

def inverse_matrix(key):

    a = key[0][0]
    b = key[0][1]
    c = key[1][0]
    d = key[1][1]

    # Calculate determinant
    determinant = a * d - b * c

    # Find determinant modulo 26
    determinant = determinant % 26

    # Find modular inverse of determinant
    determinant_inverse = mod_inverse(determinant)

    if determinant_inverse is None:
        return None

    # Calculate inverse matrix
    inverse_key = [
        [
            (determinant_inverse * d) % 26,
            (determinant_inverse * (-b)) % 26
        ],
        [
            (determinant_inverse * (-c)) % 26,
            (determinant_inverse * a) % 26
        ]
    ]

    return inverse_key


# ---------------------------------------------------------
# Function 6: Decrypt ciphertext
#
# Formula:
#
# P = K^-1 x C mod 26
# ---------------------------------------------------------

def decrypt(ciphertext, inverse_key):

    # Convert ciphertext to numbers
    numbers = text_to_numbers(ciphertext)

    plain_numbers = []

    # Process 2 characters at a time
    for i in range(0, len(numbers), 2):

        x = numbers[i]
        y = numbers[i + 1]

        # Matrix multiplication
        p1 = inverse_key[0][0] * x + inverse_key[0][1] * y
        p2 = inverse_key[1][0] * x + inverse_key[1][1] * y

        # Modulo 26
        p1 = p1 % 26
        p2 = p2 % 26

        plain_numbers.append(p1)
        plain_numbers.append(p2)

    # Convert numbers back to letters
    plaintext = numbers_to_text(plain_numbers)

    return plaintext


# =========================================================
# MAIN PROGRAM
# =========================================================

print("========== HILL CIPHER ==========")

# Take plaintext
plaintext = input("Enter plaintext: ")

# Convert to uppercase
plaintext = plaintext.upper()

# Remove spaces
plaintext = plaintext.replace(" ", "")


# ---------------------------------------------------------
# Padding
# ---------------------------------------------------------

# Since we are using a 2 x 2 matrix,
# plaintext must contain an even number of characters.

if len(plaintext) % 2 != 0:
    plaintext = plaintext + "X"


# ---------------------------------------------------------
# Key Matrix
# ---------------------------------------------------------

key = [
    [3, 3],
    [2, 5]
]


# ---------------------------------------------------------
# Display Key
# ---------------------------------------------------------

print("\nKey Matrix:")

print(key[0][0], key[0][1])
print(key[1][0], key[1][1])


# ---------------------------------------------------------
# Encryption
# ---------------------------------------------------------

ciphertext = encrypt(plaintext, key)

print("\nPlaintext :", plaintext)
print("Ciphertext:", ciphertext)


# ---------------------------------------------------------
# Find inverse key
# ---------------------------------------------------------

inverse_key = inverse_matrix(key)


if inverse_key is None:

    print("\nThis key matrix cannot be used for decryption.")
    print("The determinant has no modular inverse.")

else:

    print("\nInverse Key Matrix:")

    print(inverse_key[0][0], inverse_key[0][1])
    print(inverse_key[1][0], inverse_key[1][1])


    # -----------------------------------------------------
    # Decryption
    # -----------------------------------------------------

    decrypted_text = decrypt(ciphertext, inverse_key)

    print("\nDecrypted Text:", decrypted_text)