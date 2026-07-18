# # Task 1: Word Frequency Visualizer
# import string
# import matplotlib.pyplot as plt

# def clean_text(text):
#     """Removes punctuation and converts text to lowercase."""
#     # Create a translation table that maps all punctuation to None
#     translator = str.maketrans('', '', string.punctuation)
#     return text.translate(translator).lower()

# def count_word_frequency(text):
#     """Counts the frequency of each word in the cleaned text."""
#     cleaned_text = clean_text(text)
#     words = cleaned_text.split()
    
#     frequency = {}
#     for word in words:
#         frequency[word] = frequency.get(word, 0) + 1
        
#     return frequency

# def visualize_top_words(frequency, top_n=5):
#     """Displays the top N words and plots a bar chart."""
#     # Sort the dictionary by values in descending order
#     sorted_words = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
#     top_words = sorted_words[:top_n]
    
#     print(f"\n--- Top {top_n} Most Frequent Words ---")
#     for word, count in top_words:
#         print(f"'{word}': {count} times")
        
#     # Bonus: Plotting using matplotlib
#     words_list = [item[0] for item in top_words]
#     counts_list = [item[1] for item in top_words]
    
#     plt.figure(figsize=(8, 5))
#     plt.bar(words_list, counts_list, color='skyblue', edgecolor='black')
#     plt.title(f'Top {top_n} Most Frequent Words', fontsize=14)
#     plt.xlabel('Words', fontsize=12)
#     plt.ylabel('Frequency', fontsize=12)
#     plt.grid(axis='y', linestyle='--', alpha=0.7)
#     plt.show()

# def main():
#     print("Word Frequency Visualizer")
#     user_input = input("Enter a paragraph to analyze:\n")
    
#     if not user_input.strip():
#         print("Error: Input paragraph cannot be empty.")
#         return
        
#     freq_dict = count_word_frequency(user_input)
    
#     if freq_dict:
#         visualize_top_words(freq_dict, top_n=5)
#     else:
#         print("No valid words found to analyze.")

# if __name__ == "__main__":
#     main()
    
    
# Logic Explanation
# Data Cleaning: The clean_text function uses str.maketrans and translate to strip all standard punctuation marks cleanly and efficiently. The entire string is then cast to lowercase to ensure matching is case-insensitive.

# Frequency Mapping: The cleaned string is split into individual words via .split(). A standard dictionary loop populates word counts using .get(word, 0) to handle new entries without raising errors.

# Sorting & Visualizing: sorted() is called on the dictionary items, sorting by the dictionary value (x[1]) in reverse order to get the highest counts first.

# Matplotlib Bonus: The top 5 keys and values are split into individual lists and passed to plt.bar() to create a clean visual chart representation.








# # Task 2: Smart Palindrome Analyzer
# # Code

# def is_palindrome(sentence):
#     """Cleans the sentence of non-alphanumeric characters and checks if it's a palindrome."""
#     # Filter out spaces and special characters, keeping only alphanumeric characters
#     cleaned_chars = [char.lower() for char in sentence if char.isalnum()]
    
#     # Reconstruct the string for comparison
#     cleaned_str = "".join(cleaned_chars)
    
#     # Compare the string with its reverse
#     return cleaned_str == cleaned_str[::-1]

# def main():
#     print("Smart Palindrome Analyzer")
#     user_input = input("Enter a sentence to check:\n")
    
#     if not user_input.strip():
#         print("Error: Input cannot be empty.")
#         return
        
#     if is_palindrome(user_input):
#         print("\n✅ Yes! It is a palindrome.")
#     else:
#         print("\n❌ No. It is not a palindrome.")

# if __name__ == "__main__":
#     main()
    
    
# Logic Explanation
# Character Filtering: Instead of heavy regex, this implementation uses a list comprehension combined with the built-in string method .isalnum(). This smoothly ignores spaces, periods, commas, and special symbols while handling lowercase conversion on the fly.

# Reconstruction: "".join(cleaned_chars) brings the isolated valid characters back into a continuous, predictable string structure.

# Slicing Inversion: The classic Python slicing trick [::-1] reverses the string cleanly. The code evaluates the equality between the forward string and reversed string, returning a clean boolean truth value.






# Task 4: Secret Code Generator (Caesar Cipher)
# Code
# def encode_message(text, shift):
#     """Encodes a message by shifting alphabet letters forward."""
#     result = []
    
#     for char in text:
#         if char.isalpha():
#             # Determine base ASCII value (uppercase vs lowercase)
#             start = ord('A') if char.isupper() else ord('g') 
#             if char.islower():
#                 start = ord('a')
                
#             # Perform modular shift arithmetic
#             shifted_char = chr((ord(char) - start + shift) % 26 + start)
#             result.append(shifted_char)
#         else:
#             # Leave spaces, numbers, and symbols untouched
#             result.append(char)
            
#     return "".join(result)

# def decode_message(text, shift):
#     """Decodes a message by shifting letters backward using the same shift value."""
#     # Decoding is simply shifting in the opposite direction
#     return encode_message(text, -shift)

# def get_valid_shift():
#     """Prompts and validates the shift key integer value from the user."""
#     while True:
#         try:
#             shift = int(input("Enter shift value (integer key): "))
#             return shift
#         except ValueError:
#             print("Invalid input! Please enter a valid integer number.")

# def main_menu():
#     """Handles user interface flow and interactive terminal loop."""
#     while True:
#         print("\n==============================")
#         print("   CAESAR CIPHER VAULT SYSTEM ")
#         print("==============================")
#         print("1. Encode a Message")
#         print("2. Decode a Message")
#         print("3. Exit Program")
        
#         choice = input("Select an option (1-3): ").strip()
        
#         if choice == '1':
#             text = input("Enter message to encode: ")
#             shift = get_valid_shift()
#             encoded = encode_message(text, shift)
#             print(f"\n🔐 Encoded Message: {encoded}")
            
#         elif choice == '2':
#             text = input("Enter message to decode: ")
#             shift = get_valid_shift()
#             decoded = decode_message(text, shift)
#             print(f"\n🔓 Decoded Message: {decoded}")
            
#         elif choice == '3':
#             print("\nExiting Vault Secure Sessions. Goodbye!")
#             break
#         else:
#             print("Invalid selection! Please enter 1, 2, or 3.")

# if __name__ == "__main__":
#     main_menu()

# Logic Explanation
# ASCII Transformation: ord() converts individual characters into their baseline ASCII number values. The character baseline window is established dynamically via ord('A') or ord('a').
# Wrap-Around Handling: To ensure the shift cleanly wraps around when hitting the boundary of the alphabet, the formula uses modulo arithmetic:$$\text{New Character} = ((\text{Current ASCII} - \text{Base ASCII}) + \text{Shift}) \pmod{26} + \text{Base ASCII}$$Decryption
# Modularity: Instead of rewriting the loop logic for decode_message, it passes -shift right back into encode_message to dynamically reverse the structural loop pattern smoothly.Input Safety: get_valid_shift intercepts ValueError crashes using an explicit try-except structure block, preventing runtime crashes if users type non-numeric text keys.