# Choose two prime numbers
p = 61
q = 53

# Make the public and private keys
n = p * q
totient = (p - 1) * (q - 1)
e = 17
d = pow(e, -1, totient)  # d is the modular inverse of e

public_key = (e, n)
private_key = (d, n)

print("Public key:", public_key)
print("Private key:", private_key)

# Encrypt a short message
message = input("Message (letters only): ").lower()

# Turn each letter into a number: a=0, b=1, ..., z=25
numbers = []
for letter in message:
    if letter not in "abcdefghijklmnopqrstuvwxyz":
        print("Use letters only.")
        raise SystemExit
    numbers.append(ord(letter) - ord("a"))

encrypted = []
for number in numbers:
    encrypted.append(pow(number, public_key[0], public_key[1]))

print("Encrypted numbers:", encrypted)

# Decrypt with the private key
decrypted = ""
for number in encrypted:
    original_number = pow(number, private_key[0], private_key[1])
    decrypted += chr(original_number + ord("a"))

print("Decrypted message:", decrypted)