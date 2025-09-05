import random

def append_random_numbers(numbers_list, quantity=1):
    """Append 'quantity' random numbers to 'numbers_list'."""
    for _ in range(quantity):
        numbers_list.append(random.uniform(0, 100))  # Random float between 0 and 100

def append_random_words(words_list, quantity=1):
    """Append 'quantity' random words from a list to 'words_list'."""
    word_bank = ['join', 'love', 'smile', 'cloud', 'head', 'happy', 'peace', 'joy']
    for _ in range(quantity):
        words_list.append(random.choice(word_bank))

def main():
    # Create a list of numbers and add random numbers twice
    numbers = [16.2, 75.1, 52.3]
    append_random_numbers(numbers)
    append_random_numbers(numbers, 3)
    print("numbers", numbers)

    # Create a list of words, add random words, and print
    words = ['welcome', 'to', 'the', 'fun', 'project']
    append_random_words(words, 2)
    print("words", words)

if __name__ == "__main__":
    main()