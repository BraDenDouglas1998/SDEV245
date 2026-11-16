from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

last_message = None
last_signature = None


def sign_message():
    global last_message, last_signature

    message = input("Enter a message to sign: ")
    message_bytes = message.encode()

    signature = private_key.sign(
        message_bytes,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    last_message = message
    last_signature = signature

    print("\nMessage signed successfully!")
    print("Digital Signature:")
    print(signature.hex())


def verify_signature():
    global last_message, last_signature

    if last_signature is None:
        print("No signature found. Sign a message first.")
        return

    message = input("Enter the message to verify: ")

    try:
        public_key.verify(
            last_signature,
            message.encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        print("\nSignature is valid!")
        print("The message has not been changed.")

    except Exception:
        print("\nSignature is invalid!")
        print("The message may have been changed.")


def main():
    while True:
        print("\nDigital Signature Application")
        print("1. Sign a message")
        print("2. Verify a signature")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            sign_message()
        elif choice == "2":
            verify_signature()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")


main()
