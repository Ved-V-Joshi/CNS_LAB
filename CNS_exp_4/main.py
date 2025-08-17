def vigenere(key, text, mode):
    """
    Encrypts or decrypts text using the Vigenère cipher.
    mode='encrypt' or mode='decrypt'.
    """
    key = key.upper()
    text = text.upper().replace(" ", "")
    result = ""
    key_index = 0
    
    for char in text:
        if 'A' <= char <= 'Z':
            # Get the shift value from the key (A=0, B=1, ...)
            key_shift = ord(key[key_index % len(key)]) - ord('A')
            
            # Apply the shift
            if mode == 'encrypt':
                shifted_char_ord = (ord(char) - ord('A') + key_shift) % 26
            else: # decrypt
                shifted_char_ord = (ord(char) - ord('A') - key_shift + 26) % 26
            
            result += chr(shifted_char_ord + ord('A'))
            key_index += 1
        else:
            result += char # Keep non-alphabetic characters as they are
            
    return result


if __name__ == "__main__":
    print("Vigenère Cipher")
    key = input("Enter key: ")
    text = input("Enter text: ")
    # Encrypt
    encrypted = vigenere(key, text, 'encrypt')
    print(f"Encrypted text: {encrypted}")
    # Decrypt
    decrypted = vigenere(key, encrypted, 'decrypt')
    print(f"Decrypted text: {decrypted}")