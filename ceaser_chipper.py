alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


while True:
    print("Welcome to the Caesar Cipher!")
    print("This program can encrypt and decrypt messages using a Caesar cipher.")
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))



    def encrypt(original_text, shift_amount): 
        encrypted_text = ""
        for letter in original_text:
            if letter in alphabet:
                position = alphabet.index(letter)
                new_position = (position + shift_amount) % len(alphabet)  
                encrypted_text += alphabet[new_position]
            else:
                encrypted_text += letter
                print("Non-alphabetic character detected, it will be added unchanged.")
        print(f"Here's the encoded result: {encrypted_text}")

            
    def decrypt(original_text, shift_amount):
        decrypted_text = ""
        for letter in original_text:
            if letter in alphabet:
                position = alphabet.index(letter)
                new_position = (position - shift_amount) % len(alphabet)  
                decrypted_text += alphabet[new_position]
            else:
                decrypted_text += letter
                print("Non-alphabetic character detected, it will be added unchanged.")
        print(f"Here's the decoded result: {decrypted_text}")
            
    if direction == "encode":
        encrypt(text, shift)
    elif direction == "decode":
        decrypt(text, shift)
    else:
        print("Invalid option")
        
    restart = input("Type 'yes' if you want to restart the program, or 'no' to exit:\n").lower()
    if restart != 'yes':
        print("Thank you for using the Caesar Cipher. Goodbye!")
        break


