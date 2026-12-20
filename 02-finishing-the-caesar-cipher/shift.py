ALPHABET_SIZE: int = 26

message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = ""
for character in message:
    if "A" <= character <= "Z" or "a" <= character <= "z":
        last_letter: str = "Z"
        if "a" <= character <= "z":
            last_letter = "z"

        shifted: int = ord(character) + key
        if shifted > ord(last_letter):
            shifted -= ALPHABET_SIZE

        ciphertext += chr(shifted)
    else:
        ciphertext += character

print("Ciphertext:", ciphertext)

plaintext: str = ""
for character in ciphertext:
    if "A" <= character <= "Z" or "a" <= character <= "z":
        first_letter: str = "A"
        if "a" <= character <= "z":
            first_letter = "a"

        shifted = ord(character) - key
        if shifted < ord(first_letter):
            shifted += ALPHABET_SIZE

        plaintext += chr(shifted)
    else:
        plaintext += character

print("Plaintext:", plaintext)

assert plaintext == message