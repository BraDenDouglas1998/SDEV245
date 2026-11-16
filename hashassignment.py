import hashlib

def hash_string():
    text = input("Enter a string to hash: ")

    text_bytes = text.encode()
    hash_result = hashlib.sha256(text_bytes).hexdigest()

    print("\nSHA-256 Hash:")
    print(hash_result)


def hash_file():
    filename = input("Enter the file path: ")

    try:
        with open(filename, "rb") as file:
            file_data = file.read()
            hash_result = hashlib.sha256(file_data).hexdigest()

            print("\nSHA-256 Hash:")
            print(hash_result)

    except FileNotFoundError:
        print("Error: File not found.")


def main():
    while True:
        print("\nSHA-256 Hash Generator")
        print("1. Hash a string")
        print("2. Hash a file")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            hash_string()
        elif choice == "2":
            hash_file()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")


main()
