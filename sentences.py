import random  

def main():  
    for _ in range(6):  # Generate and print 6 sentences  
        print(make_sentence())  

def make_sentence():  
    # Generate a random quantity: 1 for singular, 2 for plural  
    quantity = random.choice([1, 2])  
    verb_tense = random.choice(['past', 'present', 'future'])  
    
    determiner = get_determiner(quantity)  
    noun = get_noun(quantity)  
    verb = get_verb(quantity, verb_tense)  
    
    # Get two prepositional phrases  
    prepositional_phrase1 = get_prepositional_phrase(quantity)  
    prepositional_phrase2 = get_prepositional_phrase(quantity)  
    
    # Get an adjective  
    adjective = get_adjective(quantity)  
    
    # Create full sentence with an adjective and two prepositional phrases  
    sentence = (f"{determiner} {adjective} {noun} {verb} "  
                f"{prepositional_phrase1} and {prepositional_phrase2}.")  
    return sentence.capitalize()  

def get_determiner(quantity):  
    """Return a randomly chosen determiner based on quantity."""  
    singular_determiners = ["a", "one", "the", "this"]  
    plural_determiners = ["some", "many", "the", "these"]  
    
    return random.choice(singular_determiners) if quantity == 1 else random.choice(plural_determiners)  

def get_noun(quantity):  
    """Return a randomly chosen noun based on quantity."""  
    singular_nouns = ["girl", "bird", "child", "cat", "dog", "man"]  
    plural_nouns = ["girls", "birds", "children", "cats", "dogs", "men"]  
    
    return random.choice(singular_nouns) if quantity == 1 else random.choice(plural_nouns)  

def get_verb(quantity, tense):  
    """Return a randomly chosen verb based on quantity and tense."""  
    verbs = {  
        'past': ['talked', 'drank'],  # For singular  
        'present': ['talks', 'drinks'],  # For singular  
        'future': ['will talk', 'will drink'],  # For singular  
        'past_plural': ['talked', 'drank'],  # For plural  
        'present_plural': ['talk', 'drink'],  # For plural  
        'future_plural': ['will talk', 'will drink']  # For plural  
    }  
    
    if quantity == 1:  
        return random.choice(verbs[tense])  
    else:  
        return random.choice(verbs[tense + "_plural"])  

def get_preposition():  
    """Return a randomly chosen preposition from a list of prepositions."""  
    prepositions = [  
        "about", "above", "across", "after", "along",  
        "around", "at", "before", "behind", "below",  
        "beyond", "by", "despite", "except", "for",  
        "from", "in", "into", "near", "of",  
        "off", "on", "onto", "out", "over",  
        "past", "to", "under", "with", "without"  
    ]  
    return random.choice(prepositions)  

def get_prepositional_phrase(quantity):  
    """Build and return a prepositional phrase composed   
    of a preposition, a determiner, and a noun by calling   
    the get_preposition, get_determiner, and get_noun functions."""  
    preposition = get_preposition()  
    determiner = get_determiner(quantity)  
    noun = get_noun(quantity)  
    
    return f"{preposition} {determiner} {noun}"  

def get_adjective(quantity):  
    """Return a randomly chosen adjective based on quantity."""  
    singular_adjectives = ["quick", "lazy", "happy", "sad", "small"]  
    plural_adjectives = ["quick", "lazy", "happy", "sad", "small"]  
    
    return random.choice(singular_adjectives) if quantity == 1 else random.choice(plural_adjectives)  

if __name__ == "__main__":  
    main()  