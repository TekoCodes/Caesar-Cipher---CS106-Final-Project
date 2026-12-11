"""Substitution Encryption System (Caesar Cipher) - CS106 Final Project.
Private helpers start with '_' (information hiding). Nothing is saved to disk."""

ENCRYPT, DECRYPT, EXIT = "1", "2", "3"
MIN_KEY, MAX_KEY = 1, 25
_ALPHABET_SIZE = 26

MSG_BAD_CHOICE = "Error: invalid choice. Please enter 1, 2 or 3."
MSG_EMPTY_MESSAGE = "Error: the message must not be empty."
MSG_BAD_KEY = "Error: the key must be a whole number between 1 and 25."


def _shift_char(ch, shift):
    """Shift one English letter (with wrap-around); other characters unchanged."""
    if "A" <= ch <= "Z":
        base = ord("A")
    elif "a" <= ch <= "z":
        base = ord("a")
    else:
        return ch
    return chr(base + (ord(ch) - base + shift) % _ALPHABET_SIZE)


def _shift_text(message, shift):
    return "".join(_shift_char(ch, shift) for ch in message)


def encrypt(message, key):
    return _shift_text(message, key)


def decrypt(message, key):
    return _shift_text(message, -key)


def is_valid_choice(text):
    return isinstance(text, str) and text.strip() in (ENCRYPT, DECRYPT, EXIT)


def is_valid_message(text):
    return isinstance(text, str) and text.strip() != ""


def is_valid_key(text):
    """Digits 0-9 only, whole number from 1 to 25."""
    if not isinstance(text, str):
        return False
    text = text.strip()
    return (text != "" and all("0" <= c <= "9" for c in text)
            and MIN_KEY <= int(text) <= MAX_KEY)


def show_menu(output_fn=print):
    output_fn("\n=== Substitution Encryption System ===")
    output_fn("1. Encrypt a message.\n2. Decrypt a message.\n3. Exit.")


def _read(prompt, is_valid, error, input_fn, output_fn):
    """Ask until the input is valid; print the error and retry otherwise."""
    while True:
        raw = input_fn(prompt)
        if is_valid(raw):
            return raw
        output_fn(error)


def read_choice(input_fn=input, output_fn=print):
    show_menu(output_fn)
    return _read("Enter your choice: ", is_valid_choice, MSG_BAD_CHOICE,
                 input_fn, output_fn).strip()


def read_message(prompt, input_fn=input, output_fn=print):
    return _read(prompt, is_valid_message, MSG_EMPTY_MESSAGE, input_fn, output_fn)


def read_key(input_fn=input, output_fn=print):
    return int(_read("Enter the key (1-25): ", is_valid_key, MSG_BAD_KEY,
                     input_fn, output_fn))


def display_result(label, result, output_fn=print):
    output_fn(f"{label}: {result}")


def run(input_fn=input, output_fn=print):
    """Main controller: menu -> input -> validate -> process -> display."""
    while True:
        choice = read_choice(input_fn, output_fn)
        if choice == EXIT:
            output_fn("Goodbye.")
            return
        prompt, process, label = (
            ("Enter the message to encrypt: ", encrypt, "Encrypted message")
            if choice == ENCRYPT else
            ("Enter the encrypted message: ", decrypt, "Original message"))
        message = read_message(prompt, input_fn, output_fn)
        key = read_key(input_fn, output_fn)
        display_result(label, process(message, key), output_fn)


def main():
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")


if __name__ == "__main__":
    main()
