# now we will write the code for the decryption process of the text using the Ceaser cipher technique.

def decryption(text, key):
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

# now we wi;=l take the required inputs from the user and call teh function to get the final decrypted text
text = input("Enter the text to be decrypted : ")
key = int(input("Enter the key (shift value) :"))
final_ans = decryption(text, key)
print(f"the final decrypted text is : {final_ans}")
print("Decrypted Text:", final_ans)
print("\nTime Complexity:") 
print("Decryption : O(n)") 
print("\nSpace Complexity:") 
print("Decryption : O(n)")