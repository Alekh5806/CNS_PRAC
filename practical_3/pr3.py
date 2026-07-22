# in this practical we will perform the enc/dec using the Polyalphabetic cipher. 

def encrypt(plaintext, key):
  plaintext = plaintext.upper()
  key = key.upper()

  result = ""
  key_index = 0 

  for ch in plaintext:
    if ch.isalpha():
      shift = ord(key[key_index % len(key)]) - ord('A') 

      encrypted_ch = chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))

      result += encrypted_ch
      key_index += 1

    
    else:
      result += ch

  return result

def decrypt(ciphertext, key):
     ciphertext = ciphertext.upper()
     key = key.upper()

     result = ""
     key_index = 0

     for ch in ciphertext:
         if ch.isalpha():
              shift = ord(key[key_index % len(key)]) - ord('A') 
              decrypted_ch = chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
              result += decrypted_ch
              key_index += 1

         else:
            result += ch

     return result
# now implement the main function to take the input from the user and call the encrypt and decrypt function using the user choice.

choice = input("Enter 'e' to encrypt or 'd' to decrypt: ")

match choice:
    case 'e':
        plaintext = input("Enter the plaintext: ")
        key = input("Enter the key: ")
        encrypted_text = encrypt(plaintext, key)
        print(f"Encrypted Text: {encrypted_text}")
    case 'd':
        ciphertext = input("Enter the ciphertext: ")
        key = input("Enter the key: ")
        decrypted_text = decrypt(ciphertext, key)
        print(f"Decrypted Text: {decrypted_text}")

print("Program completed successfully.")

      