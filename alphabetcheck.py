character = input("Enter a character: ")

if character.isalpha() and len(character) == 1:
    print("It is an alphabet.")
else:
    print("It is not an alphabet.")