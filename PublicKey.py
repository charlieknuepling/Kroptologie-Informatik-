
p = 61
q = 53

n = p * q
totient = (p - 1) * (q - 1)
e = 17
d = pow(e, -1, totient)  

public_key = (e, n)
private_key = (d, n)

print("Public key:", public_key)
print("Private key:", private_key)


message = input("Message (letters only): ").lower()


numbers = []
for letter in message:
    if letter not in "abcdefghijklmnopqrstuvwxyz":
        print("Use letters only.")
        break
    numbers.append(ord(letter) - ord("a"))

encrypted = []
for number in numbers:
    encrypted.append(pow(number, public_key[0], public_key[1]))

print("Encrypted numbers:", encrypted)


decrypted = ""
for number in encrypted:
    original_number = pow(number, private_key[0], private_key[1])
    decrypted += chr(original_number + ord("a"))

print("Decrypted message:", decrypted)