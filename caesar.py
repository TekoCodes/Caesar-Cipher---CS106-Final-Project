# Caesar Cipher - CS106 Final Project

letters = "abcdefghijklmnopqrstuvwxyz"


def encrypt(message, key):
    result = ""
    for ch in message:
        if ch.lower() in letters:
            new_ch = letters[(letters.index(ch.lower()) + key) % 26]
            if ch.isupper():
                new_ch = new_ch.upper()
            result += new_ch
        else:
            result += ch
    return result


def decrypt(message, key):
    return encrypt(message, -key)


def is_valid_message(message):  return message.strip() != ""
def is_valid_key(key):  return key.isdigit() and 1 <= int(key) <= 25


def main():
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    choice = input("Choose 1 or 2: ")
    while choice != "1" and choice != "2":
        choice = input("Error! Please enter 1 or 2: ")
    message = input("Enter the message: ")
    while not is_valid_message(message):
        message = input("Error! Message can't be empty, try again: ")
    key = input("Enter the key (1-25): ")
    while not is_valid_key(key):
        key = input("Error! Key must be a number from 1 to 25, try again: ")
    key = int(key)

    if choice == "1": print("Encrypted message:", encrypt(message, key))
    else:  print("Decrypted message:", decrypt(message, key))


if __name__ == "__main__":
    main()
