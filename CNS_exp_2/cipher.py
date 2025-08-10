import string
import random

def caesar_encrypt(plaintext, shift=7):
    """Encrypt text using Caesar cipher with optimized list comprehension."""
    result = []
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return ''.join(result)

def caesar_decrypt(ciphertext, shift=7):
    """Decrypt text using Caesar cipher."""
    return caesar_encrypt(ciphertext, -shift)

def generate_mono_key():
    """Generate monoalphabetic substitution key pairs."""
    letters = list(string.ascii_lowercase)
    shuffled = letters.copy()
    random.shuffle(shuffled)
    # Return encryption key and decryption key
    return dict(zip(letters, shuffled)), dict(zip(shuffled, letters))

def mono_encrypt(text, mono_key):
    """Encrypt text using monoalphabetic substitution cipher."""
    result = []
    for char in text:
        if char.islower():
            result.append(mono_key.get(char, char))
        elif char.isupper():
            result.append(mono_key.get(char.lower(), char).upper())
        else:
            result.append(char)
    return ''.join(result)

def mono_decrypt(text, reverse_mono_key):
    """Decrypt text using monoalphabetic substitution cipher."""
    result = []
    for char in text:
        if char.islower():
            result.append(reverse_mono_key.get(char, char))
        elif char.isupper():
            result.append(reverse_mono_key.get(char.lower(), char).upper())
        else:
            result.append(char)
    return ''.join(result)

def string_to_matrix(matrix_string, row_delimiter='\n', col_delimiter=','):
    """
    Converts a string representation of a matrix into a list of lists.

    Args:
        matrix_string (str): The string representing the matrix.
                             Rows are separated by row_delimiter,
                             and elements within a row are separated by col_delimiter.
        row_delimiter (str, optional): The character(s) separating rows. Defaults to '\n'.
        col_delimiter (str, optional): The character(s) separating columns within a row. Defaults to ','.

    Returns:
        list: A list of lists representing the matrix, with elements converted to numbers.
              Returns an empty list if the input string is empty or cannot be parsed.
    """
    if not matrix_string.strip():
        return []

    matrix = []
    rows = matrix_string.strip().split(row_delimiter)

    for row_str in rows:
        if not row_str.strip():
            continue  # Skip empty rows

        elements_str = row_str.strip().split(col_delimiter)
        row_elements = []
        for element in elements_str:
            element = element.strip()
            try:
                # Attempt to convert to integer first
                row_elements.append(int(element))
            except ValueError:
                try:
                    # Then try float
                    row_elements.append(float(element))
                except ValueError:
                    # Keep as string if conversion fails
                    row_elements.append(element)
        matrix.append(row_elements)
    return matrix

def get_user_input():
    """Get user input for cipher operations."""
    print("\n=== Cipher Operations ===")
    print("1. Caesar Cipher Encryption")
    print("2. Caesar Cipher Decryption")
    print("3. Monoalphabetic Encryption")
    print("4. Monoalphabetic Decryption")
    print("5. Convert String to Matrix")
    print("6. Exit")
    
    choice = input("\nSelect an option (1-6): ").strip()
    return choice

def main():
    """Main function to handle user interactions."""
    mono_key = None
    reverse_mono_key = None
    
    while True:
        choice = get_user_input()
        
        if choice == '1':
            text = input("Enter text to encrypt: ")
            shift = input("Enter shift value (default 7): ").strip()
            shift = int(shift) if shift.isdigit() else 7
            encrypted = caesar_encrypt(text, shift)
            print(f"Encrypted text: {encrypted}")
            
        elif choice == '2':
            text = input("Enter text to decrypt: ")
            shift = input("Enter shift value (default 7): ").strip()
            shift = int(shift) if shift.isdigit() else 7
            decrypted = caesar_decrypt(text, shift)
            print(f"Decrypted text: {decrypted}")
            
        elif choice == '3':
            if mono_key is None:
                mono_key, reverse_mono_key = generate_mono_key()
                print("Generated new monoalphabetic key.")
            text = input("Enter text to encrypt: ")
            encrypted = mono_encrypt(text, mono_key)
            print(f"Encrypted text: {encrypted}")
            
        elif choice == '4':
            if reverse_mono_key is None:
                print("No monoalphabetic key found. Please encrypt something first.")
                continue
            text = input("Enter text to decrypt: ")
            decrypted = mono_decrypt(text, reverse_mono_key)
            print(f"Decrypted text: {decrypted}")
            
        elif choice == '5':
            print("Enter matrix as string (e.g., '1,2,3\\n4,5,6' for 2x3 matrix):")
            matrix_string = input()
            row_del = input("Row delimiter (default \\n): ").strip() or '\n'
            col_del = input("Column delimiter (default ,): ").strip() or ','
            # Handle escaped newlines
            matrix_string = matrix_string.replace('\\n', '\n')
            matrix = string_to_matrix(matrix_string, row_del, col_del)
            print(f"Matrix: {matrix}")
            
        elif choice == '6':
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()
