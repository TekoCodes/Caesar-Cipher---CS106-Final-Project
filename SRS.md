# Software Requirements Specification (SRS)
## Substitution Encryption System (Caesar Cipher)
CS106 Software Engineering - Fall 2026 - Pharos University

Team members:
| # | Name | ID |
|---|---|---|
| 1 | Ahmed Alaa Belal | 202500781 |
| 2 | Ammar Yasser | 202501967 |
| 3 | Tarek Nasser | 202504900 |
| 4 | Mohamed Shehata Hassan | 202502196 |
| 5 | Youssef Maher | 202501655 |

---

## 1. Introduction

### 1.1 Purpose
This document describes the requirements of a simple program that encrypts and decrypts text messages using the Caesar cipher.

### 1.2 Scope
The system is a small console program written in Python. The user chooses to encrypt or decrypt, enters a message and a key, and the program shows the result. The program does not save anything.

### 1.3 Definitions
- **Plaintext:** the original readable message.
- **Ciphertext:** the encrypted message.
- **Key:** a number from 1 to 25 that tells how many letters to shift.
- **Caesar cipher:** each letter is replaced by the letter that comes *key* positions after it in the alphabet (with key 3: A → D, B → E, X → A).

---

## 2. Overall Description

### 2.1 Product Perspective
A standalone program. It doesn't need internet, files, or a database.

### 2.2 Product Functions
- Show a menu with three choices (Encrypt / Decrypt / Exit).
- Read a message and a key from the user.
- Check the input and show an error if it's wrong.
- Encrypt or decrypt the message and show the result.

### 2.3 Users
Any normal user. No technical knowledge is needed.

### 2.4 Operating Environment
Any computer with Python 3 installed (Windows, Linux, or Mac).

---

## 3. Functional Requirements (Story Cards)

| Story Card 1 – Show Menu |
|---|
| **As a** user, **I want** to see a menu when the program starts **so that** I can pick encrypt, decrypt or exit. |
| **Acceptance:** the menu shows "1. Encrypt a message.", "2. Decrypt a message." and "3. Exit.". Any other input shows an error and asks again. After each result the menu shows again until the user picks Exit. |
| **Priority:** High |

| Story Card 2 – Encrypt Message |
|---|
| **As a** user, **I want** to enter a message and a key **so that** I get the encrypted message. |
| **Acceptance:** "HELLO" with key 3 gives "KHOOR". |
| **Priority:** High |

| Story Card 3 – Decrypt Message |
|---|
| **As a** user, **I want** to enter an encrypted message and the same key **so that** I get the original message back. |
| **Acceptance:** "KHOOR" with key 3 gives "HELLO". Encrypt then decrypt with the same key returns the original. |
| **Priority:** High |

| Story Card 4 – Upper and Lower Case |
|---|
| **As a** user, **I want** both capital and small letters to work **so that** my message keeps its case. |
| **Acceptance:** "Hello" with key 3 gives "Khoor". |
| **Priority:** Medium |

| Story Card 5 – Keep Other Characters |
|---|
| **As a** user, **I want** spaces, numbers and symbols to stay the same **so that** the message stays readable. |
| **Acceptance:** "Hi 123 !" with key 2 gives "Jk 123 !". |
| **Priority:** Medium |

| Story Card 6 – Validate Message |
|---|
| **As a** user, **I want** the program to reject an empty message **so that** I don't get an empty result. |
| **Acceptance:** an empty message shows an error and the program asks again. |
| **Priority:** High |

| Story Card 7 – Validate Key |
|---|
| **As a** user, **I want** the program to accept only keys from 1 to 25 **so that** encryption is always correct. |
| **Acceptance:** 0, negative numbers, numbers above 25 and letters show an error and the program asks again. |
| **Priority:** High |

---

## 4. Non-Functional Requirements

| ID | Type | Requirement |
|---|---|---|
| NFR1 | Performance | The system shall display the result within 10 seconds after the user submits a valid message. |
| NFR2 | Performance | The program shall work quickly with long messages. |
| NFR3 | Usability | The program shall be easy to use with simple menus and clear error messages. |
| NFR4 | Reliability | Decrypting an encrypted message with the same key shall always return the original message. |
| NFR5 | Security / Privacy | The system shall not save messages or keys to files or databases. |
| NFR6 | Portability | The program shall run on any system that has Python 3. |

---

## 5. System Constraints
- The program must be written in Python.
- Testing must use Python's `unittest` module.
- The key must be an integer between 1 and 25.
- Only English letters (A–Z, a–z) are shifted.
- No files or databases may be used to store data.
- The interface is a text (console) interface.
