def count_letters(message: str) -> int:
    count: int = 0
    for character in message:
        if "A" <= character <= "Z" or "a" <= character <= "z":
            count += 1
    return count


message: str = input("Message: ")
print("Letters:", count_letters(message))