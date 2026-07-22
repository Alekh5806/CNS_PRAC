# in this practical, we will implement a program that will use the brute-force technique. the logic is to make 1 function decryption that takes the two inputs one is the text and the other is the key value.

def decrypt(text, key):
    decrypted_text = ""
    for ch in text:
        if ch.isalpha():
            shift = key % 26
            if ch.isupper():
                decrypted_text += chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
            elif ch.islower():
                decrypted_text += chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
        else:
            decrypted_text += ch
    return decrypted_text

text = input("Enter the text to be decrypted : ")

for key in range(0,26):
    decrypted_text = decrypt(text, key)
    print(f"Key: {key} => Decrypted Text: {decrypted_text}")  



