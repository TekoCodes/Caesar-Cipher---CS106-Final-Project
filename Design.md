# Design – Caesar Cipher System

## 1. Data Flow Diagrams (DFD)

### Level 0 (Context Diagram)
```
            message, key, choice
  +------+ --------------------->  +---------------------+
  | User |                         |  0. Caesar Cipher   |
  +------+ <---------------------  |      System         |
            result / error msg     +---------------------+
```

### Level 1
```
 +------+  choice   +-----------------+
 | User | --------> | 1.0 Show Menu & | 
 |      |           |   Get Choice    |
 |      |           +--------+--------+
 |      |                    | choice
 |      |  message, key      v
 |      | --------> +-----------------+   error msg
 |      |           | 2.0 Validate    | ------------> User
 |      |           |     Input       |
 |      |           +--------+--------+
 |      |                    | valid message, key, choice
 |      |                    v
 |      |           +-----------------+
 |      |           | 3.0 Encrypt /   |
 |      |           |     Decrypt     |
 |      |           +--------+--------+
 |      |                    | result
 |      |                    v
 |      | <-------- +-----------------+
 +------+  result   | 4.0 Display     |
                    |     Result      |
                    +-----------------+
```

### Level 2 (Process 3.0 Encrypt / Decrypt)
```
 valid message, key, choice
          |
          v
 +-------------------+   choice = 2   +--------------------+
 | 3.1 Check choice  | -------------> | 3.2 key = -key     |
 +-------------------+                +---------+----------+
          | choice = 1                          |
          v                                     |
 +-------------------+ <------------------------+
 | 3.3 Read each     |
 |     character     |
 +---------+---------+
           | character
           v
 +-------------------+  not a letter  +--------------------+
 | 3.4 Is it a       | -------------> | 3.6 Keep it as is  |
 |     letter?       |                +---------+----------+
 +---------+---------+                          |
           | letter                             |
           v                                    |
 +-------------------+                          |
 | 3.5 Shift letter  |                          |
 | (keep its case)   |                          |
 +---------+---------+                          |
           |  new character                     |
           v                                    v
 +----------------------------------------------------+
 | 3.7 Add character to result                         |
 +----------------------------------------------------+
           |
           v
         result
```

---

## 2. Structure Chart
```
                                  +-------+
                                  |  run  |
                                  +---+---+
     +-------------+--------------+---+-----------+------------------+
     |             |              |               |                  |
+----+------+ +----+-------+ +----+-----+ +-------+--------+ +-------+--------+
|read_choice| |read_message| | read_key | |encrypt/decrypt | | display_result |
+----+------+ +----+-------+ +----+-----+ +-------+--------+ +----------------+
     |             |              |               |
 show_menu,     _read +        _read +       _shift_text
 _read +     is_valid_message is_valid_key        |
 is_valid_choice                             _shift_char

 Data passed:
 read_choice  -> run : choice (1, 2 or 3)
 read_message -> run : message
 read_key     -> run : key (int)
 run -> encrypt/decrypt : message, key  -> result
 run -> display_result  : label, result
```

---

## 3. Pseudo Code

```
FUNCTION shift_char(ch, shift)
    IF ch is between 'A' and 'Z' THEN base = 'A'
    ELSE IF ch is between 'a' and 'z' THEN base = 'a'
    ELSE RETURN ch
    RETURN letter at (ch - base + shift) mod 26 from base
END FUNCTION

FUNCTION encrypt(message, key)
    RETURN shift_char applied to every character with +key
END FUNCTION

FUNCTION decrypt(message, key)
    RETURN shift_char applied to every character with -key
END FUNCTION

FUNCTION read(prompt, is_valid, error)
    LOOP
        INPUT text
        IF is_valid(text) THEN RETURN text
        DISPLAY error
    END LOOP
END FUNCTION

FUNCTION run
    LOOP
        DISPLAY menu (1 Encrypt, 2 Decrypt, 3 Exit)
        choice = read("Enter your choice", is_valid_choice)
        IF choice = 3 THEN DISPLAY "Goodbye." and STOP
        message = read("Enter the message", is_valid_message)
        key     = read("Enter the key (1-25)", is_valid_key)
        IF choice = 1 THEN DISPLAY encrypt(message, key)
        ELSE DISPLAY decrypt(message, key)
    END LOOP
END FUNCTION
```
