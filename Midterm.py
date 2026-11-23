import hashlib
from cryptography.fernet import Fernet

message = input("Enter a message to encrypt: ")

original_data = message.encode()

original_hash = hashlib.sha256(original_data).hexdigest()

key = Fernet.generate_key()
cipher = Fernet(key)

encrypted_message = cipher.encrypt(original_data)

decrypted_message = cipher.decrypt(encrypted_message)

decrypted_hash = hashlib.sha256(decrypted_message).hexdigest()

print("\n--- Encryption Results ---")
print("Original Message:", message)
print("SHA-256 Hash:", original_hash)
print("Encrypted Message:", encrypted_message.decode())

print("\n--- Decryption Results ---")
print("Decrypted Message:", decrypted_message.decode())
print("Decrypted SHA-256 Hash:", decrypted_hash)

if original_hash == decrypted_hash:
    print("\nIntegrity Verification: SUCCESS")
    print("The message has not been altered.")
else:
    print("\nIntegrity Verification: FAILED")
    print("The message may have been altered.")
