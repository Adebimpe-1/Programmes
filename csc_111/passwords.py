# Password Strength Checker Program
# Enhancement for creativity: Efficient dictionary and password list loading, pattern detection,
# as well as detailed password validation processes.

# Character lists for password complexity detection
LOWER = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
SPECIAL = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", '"', "'", ",", ".", "<", ">", "?", "/", "`", "~"]

# Load dictionary and top passwords into sets for efficiency
def load_word_list(filename):
    results = set()
    try:
        with open("wordlist.txt", "r", encoding="utf-8") as file:
            for line in file:
                results.add(line.strip())
    except FileNotFoundError:
        print(f"Warning: {filename} not found. Continuing without it.")
    return results

dictionary_words = load_word_list("wordlist.txt")
top_passwords = load_word_list("toppasswords.txt")
dictionary_words_lower = {w.lower() for w in dictionary_words}

# 1. Check if a word exists in a file, with case sensitivity
def word_in_file(word, filename, case_sensitive=False):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line_word = line.strip()
                if case_sensitive:
                    if line_word == word:
                        return True
                else:
                    if line_word.lower() == word.lower():
                        return True
        return False
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return False

# 2. Check if any character in a word is in a character list
def word_has_character(word, character_list):
    for ch in word:
        if ch in character_list:
            return True
    return False

# 3. Calculate the complexity of a given word
def word_complexity(word):
    score = 0
    if word_has_character(word, LOWER):
        score += 1
    if word_has_character(word, UPPER):
        score += 1
    if word_has_character(word, DIGITS):
        score += 1
    if word_has_character(word, SPECIAL):
        score += 1
    return score

# Enhancement
def has_repeated_substring(password):
    length = len(password)
    for size in range(2, length // 2 + 1):
        for start in range(length - 2*size + 1):
            substring = password[start:start+size]
            if substring in password[start+size:]:
                return True
    return False

# 4. Checks for password and computes its strength
def password_strength(password, min_length=10, strong_length=16):
    # Check if password is in top passwords list (case-sensitive)
    if password in top_passwords:
        print("Password is a commonly used password and is not secure.")
        return 0
    
    # Check dictionary list (case-insensitive)
    if password.lower() in dictionary_words_lower:
        print("Password is a dictionary word and is not secure.")
        return 0
    
    # Length checks
    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1
    if len(password) > strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5
    
    # Calculate complexity
    complexity_score = word_complexity(password)
    
    # Base strength + complexity
    strength = 1 + complexity_score
    
    # Enhancement: warn about repeated substrings
    if has_repeated_substring(password):
        print("Warning: Password contains repeated patterns. Consider using a more unique password.")
        # Increase strength slightly for creativity, optional
        if strength < 4:
            strength += 1
    
    return strength

# User interaction loop
def main():
    print("Welcome to the Password Strength Checker.")
    while True:
        pwd = input("Enter a password to check (or 'q' to quit): ")
        if pwd.lower() == 'q':
            print("Exiting the program. Stay secure!")
            break
        strength = password_strength(pwd)
        print(f"Strength score for the password: {strength}")

# Run the program if executed as main
if __name__ == "__main__":
    main()