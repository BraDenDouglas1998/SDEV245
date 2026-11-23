CONFIDENTIALITY- The app uses AES symmetric encryption to protect the users message. The key is randomly generated, making it unreadable to anyone who doesn't have the key.

INTEGRITY - The app uses SHA-256 hashing to verify that the message is unchanged. It creates a hash of the original message, then compares that to the decrypted messages hash to determine if the data is changed or not.

AVAILABILITY - The app demonstrates availability by allowing the user to create a message, encrypt then decrypt it, as well as retrieve the original data while the program is running. 

ENTROPY AND KEY GENERATION - This app generates a secure random key that is used for encryption and decryption. The key is only available while the app is running, and a new one is generated each time the program runs to avoid the same key being used multiple times.