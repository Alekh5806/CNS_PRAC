# this is the second example of the practical 1, which is to demonstrate the use of enc/dec using the modified Ceaser cipher technique.

# LOGIC :- enc logic is if the alphabet index is even then increase the value by one else decrease the key value by one and then apply the Ceaser cipher technique to get the final encrypted text.
# LOGIC :- dec logic is if the alphabet index is even then decrease the value by one else increase the key value by one and then apply the Ceaser cipher technique to get the final decrypted text.

# HOW TO FIND THE INDEX :- to find the index of the alphabet we will minus the ord(ch) - ord('a/A') to get the index of the alphabet in the range of 0-25.

# for the encryption process we will write the code for the modified ceaser cipher technique.
def encrypt_modified(text, key):
    encrypted_text = ""

    for ch in text:
        if ch.isalpha():
            shift = key % 26
            if ch.isupper():
                base = ord('A')
            else:
                base = ord('a')
            index = ord(ch) - base
            if index % 2 == 0:
                shift = (shift + 1) % 26
            else:
                shift = (shift - 1) % 26
            encrypted_text += chr((index + shift) % 26 + base)
        else:
            encrypted_text += ch
    return encrypted_text

def decrypt_modified(text, key):
    decrypted_text = ""
    for ch in text:
        if ch.isalpha():
            if ch.isupper():
                base = ord('A')
            else:
                base = ord('a')
            index = ord(ch) - base
            # Try even-index encryption reversal
            original_even = (index - (key + 1)) % 26
            if original_even % 2 == 0:
                original_index = original_even
            else:
                # Otherwise it must have come from odd-index encryption
                original_index = (index - (key - 1)) % 26
            decrypted_text += chr(original_index + base)
        else:
            decrypted_text += ch
    return decrypted_text

text = input("Enter the text to be encrypted : ")
key = int(input("Enter the key (shift value) :"))
final_ans = encrypt_modified(text, key)
print(f"the final encrypted text is : {final_ans}")

text = input("Enter the text to be decrypted : ")
key = int(input("Enter the key (shift value) :"))
final_ans = decrypt_modified(text, key)
print(f"the final decrypted text is : {final_ans}")