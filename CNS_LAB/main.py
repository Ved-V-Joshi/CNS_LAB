# Caesar Cipher (Substitution)
def caesar(text, key, decrypt=False):
    shift = -key if decrypt else key
    result = ""
    for c in text:
        if c.isalpha():
            base = 65 if c.isupper() else 97
            result += chr((ord(c) - base + shift) % 26 + base)
        else:
            result += c
    return result

# Columnar Transposition
def columnar(text, key, decrypt=False):
    cols = len(key)
    order = sorted(range(cols), key=lambda i: key[i])
    
    if decrypt:
        rows = len(text) // cols
        # Reconstruct columns in original order
        col_data = []
        start = 0
        for i in order:
            col_data.append((i, text[start:start+rows]))
            start += rows
        # Sort by original position
        col_data.sort()
        result = ""
        for r in range(rows):
            for c in range(cols):
                if r < len(col_data[c][1]):
                    result += col_data[c][1][r]
        return result.rstrip('_')
    else:
        # Pad and create matrix
        pad_needed = (cols - len(text) % cols) % cols
        text += '_' * pad_needed
        matrix = [text[i:i+cols] for i in range(0, len(text), cols)]
        result = ""
        for i in order:
            for row in matrix:
                result += row[i]
        return result

# Product Cipher
def product_cipher(text, caesar_key, columnar_key, decrypt=False):
    if decrypt:
        temp = columnar(text, columnar_key, True)
        return caesar(temp, caesar_key, True)
    else:
        temp = caesar(text, caesar_key, False)
        return columnar(temp, columnar_key, False)

# Test
text = "HI I AM VED J from D15A"
caesar_key = 4
columnar_key = "KEY"

print("Original:", text)
encrypted = product_cipher(text, caesar_key, columnar_key)
print("Encrypted:", encrypted)
decrypted = product_cipher(encrypted, caesar_key, columnar_key, True)
print("Decrypted:", decrypted)