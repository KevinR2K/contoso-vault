def count_letters(message: str) -> int:
    count: int = 0
    for character in message:
         if character.isalpha():
            count += 1
    return count


message: str = input("Message: ")
print("Letters:", count_letters(message))