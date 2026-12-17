alphabet = [
    "a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
    "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
    "u", "v", "w", "x", "y", "z"
]

ListA = [
    "q", "w", "e", "r", "t", "y", "u", "i", "o", "p",
    "a", "s", "d", "f", "g", "h", "j", "k", "l", "z",
    "x", "c", "v", "b", "n", "m"
]

ListB = [
    "m", "n", "b", "v", "c", "x", "z", "l", "k", "j",
    "h", "g", "f", "d", "s", "a", "p", "o", "i", "u",
    "y", "t", "r", "e", "w", "q"
]

ListC = [
    "p", "l", "m", "o", "k", "n", "i", "j", "b", "u",
    "h", "v", "y", "g", "c", "t", "f", "x", "r", "d",
    "z", "e", "s", "w", "a", "q"
]

Reflector = [
    "z", "y", "x", "w", "v", "u", "t", "s", "r", "q",
    "p", "o", "n", "m", "l", "k", "j", "i", "h", "g",
    "f", "e", "d", "c", "b", "a"
]git commit -m @

posA = 0
posB = 0
posC = 0

message = []
messagenew = []

while True:
    letter = input("Enter one letter (blank to finish): ").lower()

    if letter == "":
        break

    if len(letter) != 1 or letter not in alphabet:
        print("Please enter one letter from a to z.")
        continue

    message.append(letter)

    # Step the rotors before processing this letter.
    posA = (posA + 1) % 26
    if posA == 0:
        posB = (posB + 1) % 26
        if posB == 0:
            posC = (posC + 1) % 26

    # Forward through rotor A
    index = (alphabet.index(letter) + posA) % 26
    letter = ListA[index]
    letter = alphabet[(alphabet.index(letter) - posA) % 26]

    # Forward through rotor B
    index = (alphabet.index(letter) + posB) % 26
    letter = ListB[index]
    letter = alphabet[(alphabet.index(letter) - posB) % 26]

    # Forward through rotor C
    index = (alphabet.index(letter) + posC) % 26
    letter = ListC[index]
    letter = alphabet[(alphabet.index(letter) - posC) % 26]

    # Reflector
    letter = Reflector[alphabet.index(letter)]

    # Backward through rotor C
    index = (alphabet.index(letter) + posC) % 26
    letter = alphabet[ListC.index(alphabet[index])]
    letter = alphabet[(alphabet.index(letter) - posC) % 26]

    # Backward through rotor B
    index = (alphabet.index(letter) + posB) % 26
    letter = alphabet[ListB.index(alphabet[index])]
    letter = alphabet[(alphabet.index(letter) - posB) % 26]

    # Backward through rotor A
    index = (alphabet.index(letter) + posA) % 26
    letter = alphabet[ListA.index(alphabet[index])]
    letter = alphabet[(alphabet.index(letter) - posA) % 26]

    messagenew.append(letter)

    print(f"Position of first wheel: {posA}")
    print(f"Position of second wheel: {posB}")
    print(f"Position of third wheel: {posC}")
    print(f"Letters entered: {message}")
    print(f"Output letters: {messagenew}")
    



