# this is the third question of the practical 1 :- ceaser cipher using the file handling technique.

def encrypt_caesar(text, key):
    encrypted_text = ""
    for char in text:
        if char.isupper():
            encrypted_text += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        elif char.islower():
            encrypted_text += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        else:
            encrypted_text += char
    return encrypted_text

def decrypt_caesar(text, key):
    decrypted_text = ""
    for char in text:
        if char.isupper():
            decrypted_text += chr((ord(char) - ord('A') - key) % 26 + ord('A'))
        elif char.islower():
            decrypted_text += chr((ord(char) - ord('a') - key) % 26 + ord('a'))
        else:
            decrypted_text += char
    return decrypted_text



key = int(input("Enter key: "))
# Step 1: Read plaintext from file
with open("input.txt", "r") as file:
    plain_text = file.read()

# Step 2: Encrypt plaintext
encrypted_text = encrypt_caesar(plain_text, key)

# Step 3: Save encrypted text in file
with open("encrypted.txt", "w") as file:
    file.write(encrypted_text)

# Step 4: Decrypt encrypted text
decrypted_text = decrypt_caesar(encrypted_text, key)

# Step 5: Save decrypted text in file
with open("decrypted.txt", "w") as file:
    file.write(decrypted_text)

print("File handling Caesar Cipher completed successfully.")

print("Encrypted text saved in encrypted.txt")

print("Decrypted text saved in decrypted.txt")