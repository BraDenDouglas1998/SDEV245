README – Python Encryption and Decryption

Project Overview

This project demonstrates two methods of encryption and decryption using Python: symmetric encryption and asymmetric encryption.

The program takes a short message, encrypts it, and then decrypts it back into its original readable form.

1. SHA-256 Hash Generator

The SHA-256 application uses Python's built-in hashlib library to generate hashes for text strings and files. The user can enter text or provide a file path, and the program produces a 64-character hexadecimal hash. This demonstrates how hashing can be used to verify data integrity.

2. Caesar Cipher Application

The Caesar cipher application encrypts and decrypts messages by shifting letters through the alphabet. The user chooses whether to encrypt or decrypt and enters a shift amount. The program uses Python functions, loops, and conditional statements to perform the substitution. This demonstrates basic encryption and decryption.

3. Digital Signature Application

The digital signature application uses the Python cryptography library to simulate signing and verifying messages with RSA encryption. It generates a private and public key pair. The private key signs messages, while the public key verifies the signature. SHA-256 is used to hash the message, and the program checks whether a message has been modified after signing.

Requirements

Python 3

cryptography library for the digital signature application

Install the required library using:

pip install cryptography

Running the Applications

Each application is a separate Python file and can be run independently:

hashassignment.py

hashassignment2.py

hashassignment3.py
