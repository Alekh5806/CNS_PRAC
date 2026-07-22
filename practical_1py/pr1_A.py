# this code is for the encryption process of the text using the Ceaser cipher technique.

def encrypt(text, key):
    encrypted_text = ""
    for ch in text:
        if ch.isalpha():
            # instead of using the key directly, we can use the modulo operator to ensure that the shift is within the range of 0-25
            shift = key % 26
            if ch.isupper():
                encrypted_text += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
            elif ch.islower():
                encrypted_text += chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))
        else:
            encrypted_text += ch

    return encrypted_text


# now we will call the function after takinf the input from the user for the text and the key
text = input("Enter the text to be encrypted: ")
key = int(input("Enter the key (shift value): "))
final_ans = encrypt(text, key)
print(f"the final encrypted text is : {final_ans}")
print("\nTime Complexity:")
print("Encryption : O(n)") 
print("\nSpace Complexity:")
print("Encryption : O(n)") 
