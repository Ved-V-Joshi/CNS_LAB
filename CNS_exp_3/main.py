
def generate_matrix(key):
    """Generates the 5x5 Playfair matrix."""
    # Create the initial matrix alphabet, treating 'I' and 'J' as one
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    matrix = []
    # Add unique key characters to the matrix
    for char in key.upper():
        if char not in matrix and char in alphabet:
            matrix.append(char)
    # Add remaining alphabet characters
    for char in alphabet:
        if char not in matrix:
            matrix.append(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_pos(matrix, char):
    """Finds the (row, col) position of a character in the matrix."""
    for r, row in enumerate(matrix):
        for c, col_char in enumerate(row):
            if col_char == char:
                return r, c
    return -1, -1 # Should not happen with valid input

def playfair(key, text, mode):
    """
    Encrypts or decrypts text using the Playfair cipher.
    mode=1 for encrypt, mode=-1 for decrypt.
    """
    matrix = generate_matrix(key)
    text = text.upper().replace("J", "I").replace(" ", "")
    result = ""
    
    # Prepare digraphs (pairs of letters)
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            b = 'X'
            i -= 1 # Process the current character again with 'X'
        
        r1, c1 = find_pos(matrix, a)
        r2, c2 = find_pos(matrix, b)
        
        # Apply Playfair rules
        if r1 == r2: # Same row
            result += matrix[r1][(c1 + mode) % 5] + matrix[r2][(c2 + mode) % 5]
        elif c1 == c2: # Same column
            result += matrix[(r1 + mode) % 5][c1] + matrix[(r2 + mode) % 5][c2]
        else: # Rectangle
            result += matrix[r1][c2] + matrix[r2][c1]
        
        i += 2
        
    return result


if __name__ == "__main__":
    print("Playfair Cipher")
    key = input("Enter key: ")
    text = input("Enter text: ")
    # Encrypt
    encrypted = playfair(key, text, 1)
    print(f"Encrypted text: {encrypted}")
    # Decrypt
    decrypted = playfair(key, encrypted, -1)
    print(f"Decrypted text: {decrypted}")
