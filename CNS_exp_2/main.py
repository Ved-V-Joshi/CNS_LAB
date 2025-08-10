from cipher import (caesar_encrypt, caesar_decrypt, generate_mono_key, 
                   mono_encrypt, mono_decrypt, string_to_matrix)
import time
import sys
import itertools


def show_spinner(message, duration=2):
    """Display a spinner animation for visual feedback."""
    spinner = itertools.cycle(['|', '/', '-', '\\'])
    end_time = time.time() + duration
    while time.time() < end_time:
        sys.stdout.write(f"\r{message} " + next(spinner))
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write('\r' + ' ' * (len(message) + 2) + '\r')

def demo_combined_encryption():
    """Demonstrate combined Caesar and Monoalphabetic encryption."""
    plaintext = input("Enter plaintext for combined encryption demo: ")
 
    print("\nStarting combined encryption...")
    show_spinner("Encrypting using Caesar Cipher", 2)
    caesar_out = caesar_encrypt(plaintext, shift=3)
    print(f"After Caesar Encryption: {caesar_out}")

    show_spinner("Encrypting using Monoalphabetic Cipher", 2)
    mono_key, reverse_key = generate_mono_key()
    mono_out = mono_encrypt(caesar_out, mono_key)
    print(f"Final Ciphertext after Monoalphabetic Substitution: {mono_out}")

    print("\nStarting decryption...")
    show_spinner("Decrypting using Monoalphabetic Cipher", 2)
    mono_decrypted = mono_decrypt(mono_out, reverse_key)
    print(f"After Mono Decryption: {mono_decrypted}")

    show_spinner("Decrypting using Caesar Cipher", 2)
    caesar_decrypted = caesar_decrypt(mono_decrypted, shift=3)
    print(f"Final Recovered Plaintext: {caesar_decrypted}")

def demo_matrix_conversion():
    """Demonstrate string to matrix conversion."""
    print("\n=== Matrix Conversion Demo ===")
    print("Example matrix string: '1,2,3\\n4,5,6\\n7,8,9'")
    
    # Demo with different delimiters
    examples = [
        ("1,2,3\n4,5,6\n7,8,9", "\n", ",", "Standard CSV format"),
        ("1 2 3|4 5 6|7 8 9", "|", " ", "Pipe and space delimiters"),
        ("1.5,2.7,3.1\n4.2,5.8,6.3", "\n", ",", "Float numbers"),
        ("a,b,c\n1,2,3\nα,β,γ", "\n", ",", "Mixed content")
    ]
    
    for matrix_str, row_del, col_del, description in examples:
        print(f"\n{description}:")
        print(f"Input: '{matrix_str}'")
        result = string_to_matrix(matrix_str, row_del, col_del)
        print(f"Matrix: {result}")

def main():
    """Main function with menu-driven interface."""
    while True:
        print("\n" + "="*50)
        print("           CIPHER & MATRIX TOOLKIT")
        print("="*50)
        print("1. Combined Encryption Demo (Caesar + Mono)")
        print("2. Matrix Conversion Demo")
        print("3. Interactive Cipher Operations")
        print("4. Exit")
        
        choice = input("\nSelect an option (1-4): ").strip()
        
        if choice == '1':
            demo_combined_encryption()
        elif choice == '2':
            demo_matrix_conversion()
        elif choice == '3':
            # Import and run the interactive function from cipher.py
            from cipher import main as cipher_main
            cipher_main()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()
