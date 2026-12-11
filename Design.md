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
                         +--------+
                         |  main  |
                         +---+----+
      +----------------+-----+----------+-----------+
      |                |                |           |
+-----+----------+ +---+---------+ +----+----+ +----+----+
|is_valid_message| | is_valid_key| | encrypt | | decrypt |
+----------------+ +-------------+ +---------+ +----+----+
                                        ^           |
                                        +-----------+
                                      decrypt calls encrypt(-key)

 Data passed:
 main -> is_valid_message : message      -> True/False
 main -> is_valid_key     : key          -> True/False
 main -> encrypt/decrypt  : message, key -> result
```

---

## 3. Pseudo Code

```
FUNCTION encrypt(message, key)
    result = ""
    FOR each ch IN message
        IF ch is uppercase THEN
            result = result + letter shifted by key from 'A' (mod 26)
        ELSE IF ch is lowercase THEN
            result = result + letter shifted by key from 'a' (mod 26)
        ELSE
            result = result + ch
        END IF
    END FOR
    RETURN result
END FUNCTION

FUNCTION decrypt(message, key)
    RETURN encrypt(message, -key)
END FUNCTION

FUNCTION is_valid_key(text)
    IF text is not made of digits only THEN RETURN false
    key = integer(text)
    IF key >= 1 AND key <= 25 THEN RETURN true
    RETURN false
END FUNCTION

MAIN
    REPEAT
        DISPLAY "1. Encrypt a message"
        DISPLAY "2. Decrypt a message"
        INPUT choice
        IF choice is not 1 or 2 THEN DISPLAY error
    UNTIL choice is 1 or 2

    REPEAT
        INPUT message
        IF message is empty THEN DISPLAY error
    UNTIL message is not empty

    REPEAT
        INPUT key
        IF NOT is_valid_key(key) THEN DISPLAY error
    UNTIL key is valid

    IF choice = 1 THEN
        DISPLAY encrypt(message, key)
    ELSE
        DISPLAY decrypt(message, key)
    END IF
END MAIN
```
