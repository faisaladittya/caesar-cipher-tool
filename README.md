# Caesar Cipher Tool

A Python script (`caesar_cipher.py`) that encrypts and decrypts text using the Caesar cipher with input validation and case preservation.

## Features
- **Encrypt & Decrypt:** Supports both encryption (`encrypt=True`) and decryption (`encrypt=False`) via `caesar()`, `encrypt()`, and `decrypt()`.
- **Case Preservation:** Translates both lowercase and uppercase letters while keeping punctuation and spaces intact.
- **Input Validation:** Checks that `text` is a string, `shift` is a non-boolean integer, and `shift` falls between `1` and `25`.

## Usage
```bash
python caesar_cipher.py
```
