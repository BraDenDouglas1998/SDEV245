def encrypt_message():
    message = input("Enter a message to encrypt: ")
    shift = int(input("Enter the shift amount: "))

    encrypted_message = ""

    for letter in message:
        if letter.isalpha():
            if letter.isupper():
                base = ord('A')
            else:
                base = ord('a')

            new_letter = chr((ord(letter) - base + shift) % 26 + base)
            encrypted_message += new_letter
        else:
            encrypted_message += letter

    print("\nEncrypted Message:")
    print(encrypted_message)


def decrypt_message():
    message = input("Enter a message to decrypt: ")
    shift = int(input("Enter the shift amount: "))

    decrypted_message = ""

    for letter in message:
        if letter.isalpha():
            if letter.isupper():
                base = ord('A')
            else:
                base = ord('a')

            new_letter = chr((ord(letter) - base - shift) % 26 + base)
            decrypted_message += new_letter
        else:
            decrypted_message += letter

    print("\nDecrypted Message:")
    print(decrypted_message)


def main():
    while True:
        print("\nCaesar Cipher Application")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            encrypt_message()
        elif choice == "2":
            decrypt_message()
        elif choice == "3":
            print("Closing Caesar Cipher Application.")
            break
        else:
            print("Invalid selection. Please try again.")


main()