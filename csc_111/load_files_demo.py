import os

# Function to load words from a file into a set
def load_word_list(filename):
    words = set()
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                words.add(line.strip())
        print(f"Loaded {len(words)} words from {filename}")
    except FileNotFoundError:
        print(f"Error: {filename} not found. Please check the filename and location.")
    return words

# Verify current working directory
print("Current working directory:", os.getcwd())

# Load the files
top_passwords = load_word_list("toppasswords.txt")
dictionary_words = load_word_list("wordlist.txt")

# Optional: Print first few words for verification
print("Sample of top passwords:", list(top_passwords)[:5])
print("Sample of dictionary words:", list(dictionary_words)[:5])