ALPHABET_SIZE: int = 26


def shift_char(character: str, key: int) -> str:
    if "A" <= character <= "Z":
        start: str = "A"
        end: str = "Z"
    elif "a" <= character <= "z":                      
        start = "a"
        end = "z"
    else:
        return character            

    shifted: int = ord(character) + key
    if shifted > ord(end):         
        shifted -= ALPHABET_SIZE
    if shifted < ord(start):                        
        shifted += ALPHABET_SIZE

    return chr(shifted)

def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)

assert plaintext == message